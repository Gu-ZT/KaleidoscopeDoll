# -*- coding: utf-8 -*-
import time

from QuModLibs.Client import *
from utils import *


@Listen(Events.ClientBlockUseEvent)
def client_block_use_event(args={}):
    block_name = args["blockName"]
    if is_kaleidoscope_items(block_name):
        if is_kaleidoscope_gift_box(block_name):
            return

        player_id = args['playerId']
        extra_data = clientApi.GetEngineCompFactory().CreateModAttr(player_id)
        timestamp = time.time()

        if extra_data.GetAttr(COOLDOWN_KEY) and timestamp - extra_data.GetAttr(COOLDOWN_KEY) < 0.5:
            return
        player = clientApi.GetEngineCompFactory().CreatePlayer(clientApi.GetLocalPlayerId())
        # 触发挥手动画
        player.Swing()
