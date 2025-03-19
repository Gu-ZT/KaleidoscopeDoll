COOLDOWN_KEY = "kaleidoscope_doll:block_use_timestamp"


def is_kaleidoscope_doll(block_name):
    if is_kaleidoscope_items(block_name):
        return not is_kaleidoscope_gift_box(block_name) and not is_kaleidoscope_doll_machine(block_name)
    else:
        return False


def is_kaleidoscope_items(block_name):
    return block_name.startswith("kaleidoscope_doll:")


def is_kaleidoscope_gift_box(block_name):
    if block_name == "kaleidoscope_doll:purple_doll_gift_box":
        return True
    if block_name == "kaleidoscope_doll:green_doll_gift_box":
        return True
    if block_name == "kaleidoscope_doll:yellow_doll_gift_box":
        return True
    return False


def is_kaleidoscope_doll_machine(block_name):
    return block_name == "kaleidoscope_doll:doll_machine"
