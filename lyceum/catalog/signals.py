__all__ = ()

import sorl.thumbnail


def sorl_delete(**kwargs):
    sorl.thumbnail.delete(kwargs['file'])
