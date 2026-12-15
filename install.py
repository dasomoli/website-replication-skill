"""Install this reviewed checkout. No pull, self-update or project scripts."""
import argparse
import os
from pathlib import Path
import shutil
import tempfile

NAME = 'website-replication-skill'
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT
FILES = ['SKILL.md', 'agents', 'references', 'LICENSE']


def stage_copy(stage):
    for item in FILES:
        src = SOURCE / item
        if src.is_symlink() or (src.is_dir() and any(p.is_symlink() for p in src.rglob('*'))):
            raise ValueError(f'Untrusted link in {item}')
        if src.is_dir():
            shutil.copytree(src, stage / item)
        else:
            shutil.copyfile(src, stage / item)

    if 'allow_implicit_invocation: false' not in (stage / 'agents/openai.yaml').read_text():
        raise ValueError('Expected explicit-only invocation')
    if list(stage.rglob('SKILL.md')) != [stage / 'SKILL.md']:
        raise ValueError('Unexpected nested skill')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--update', action='store_true', help='Back up and replace a previous installation')
    args = parser.parse_args()
    os.umask(0o077)
    home = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex').expanduser()
    if not home.is_absolute():
        parser.error('CODEX_HOME must be absolute')
    skills = home / 'skills'
    skills.mkdir(parents=True, exist_ok=True)
    target = skills / NAME
    if skills.is_symlink() or target.is_symlink():
        parser.error('Refusing a linked skills directory or target')
    if target.exists() and (not args.update or not (target / 'SKILL.md').is_file()):
        parser.error('Existing destination. Check it and use --update only for a skill installation.')
    with tempfile.TemporaryDirectory(dir=home, prefix='.stage-') as temporary:
        stage = Path(temporary) / NAME
        stage.mkdir()
        stage_copy(stage)
        backup = None
        if target.exists():
            if not args.update or target.is_symlink():
                parser.error('Destination changed during staging')
            backup = Path(tempfile.mkdtemp(dir=home, prefix='skill-backup-')) / NAME
            target.rename(backup)
            print('Backup:', backup)
        try:
            stage.rename(target)
        except OSError:
            if backup and not target.exists():
                backup.rename(target)
            raise
    print('Installed:', target)


if __name__ == '__main__':
    main()
