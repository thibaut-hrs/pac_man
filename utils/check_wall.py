def _has_N_wall(cell: int) -> bool:
    """Returns True/False whether the cell has a north wall"""
    return bool(cell & 1)


def _has_E_wall(cell: int) -> bool:
    """Returns True/False whether the cell has a east wall"""
    return bool(cell & 2)


def _has_S_wall(cell: int) -> bool:
    """Returns True/False whether the cell has a south wall"""
    return bool(cell & 4)


def _has_W_wall(cell: int) -> bool:
    """Returns True/False whether the cell has a west wall"""
    return bool(cell & 8)
