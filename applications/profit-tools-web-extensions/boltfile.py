import os
import sys

import bolt

PACKAGE_ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(PACKAGE_ROOT, 'src', 'profit_tools_web_extensions')
TEST_DIR = os.path.join(PACKAGE_ROOT, 'tests')

bolt.register_task('default', ['clear-pyc', 'ut'])
bolt.register_task('ut', ['shell.pytest'])
bolt.register_task('clear-pyc', [
    'delete-pyc',
    'delete-pyc.from-tests'
])



config = {
    'delete-pyc': {
        'sourcedir': SRC_DIR,
        'recursive': True,
        'from-tests': {
            'sourcedir': TEST_DIR,
        }
    },
    'shell': {
        'pytest': {
            'command': sys.executable,
            'arguments': ['-m', 'pytest', TEST_DIR],
        }
    }
}


