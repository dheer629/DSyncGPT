import os
import subprocess
from unittest.mock import patch

import pytest
from dvsynq import ericli


def test_paths():
    assert ericli.local_launcher(r"C:\Program Files (x86)\Tools\ericli.cmd")
    for path in ['ericli.exe', r'\\server\dir\tool.cmd', r'C:\tool.ps1', 'C:/x.cmd & run.exe',
                 'C:/%var%.exe', 'C:/x"y.cmd', 'C:/bad\nfile.exe', 'C:/../a.exe']:
        assert not ericli.local_launcher(path)


def test_confirm(monkeypatch):
    path = r'C:\Tools\ericli.cmd'
    monkeypatch.setenv('SystemRoot', r'C:\Windows')
    monkeypatch.setattr(subprocess, 'CREATE_NEW_CONSOLE', 16, raising=False)
    with patch.object(ericli, 'detect', return_value={'path': path}), patch.object(subprocess, 'Popen') as popen:
        for data in [{}, {'path': path}, {'approve': True, 'path': 'C:/other.exe'},
                     {'approve': True, 'path': path, 'command': 'foo'}]:
            with pytest.raises(ValueError):
                ericli.launch(data)
        popen.assert_not_called()
        assert ericli.launch({'approve': True, 'path': path})['launched']
        popen.assert_called_once()
        assert popen.call_args.kwargs['creationflags'] == 16


@pytest.mark.skipif(os.name != 'nt', reason='Requires Windows CMD')
def test_real_cmd(tmp_path, monkeypatch):
    folder = tmp_path / "CLI test"
    folder.mkdir()
    launcher = folder / "ericli.cmd"
    launcher.write_text('@echo FIXTURE_OK\n')
    monkeypatch.delenv("DVSYNQ_ERICLI_PATH", raising=False)
    monkeypatch.setenv("PATH", str(folder))
    assert ericli.detect()['path'] == str(launcher)
    output = subprocess.check_output(ericli.command(str(launcher)).replace(' /K ', ' /C '),
                                     text=True, timeout=10)
    assert output.count('FIXTURE_OK') == 1
    monkeypatch.setenv('DVSYNQ_ERICLI_PATH', 'invalid')
    assert 'path' not in ericli.detect()
