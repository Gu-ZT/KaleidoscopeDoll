# -*- coding: utf-8 -*-
import random
import time

from common.minecraftEnum import ItemPosType

from QuModLibs.Server import *
from utils import *


@Listen(Events.DestroyBlockEvent)
def block_destroy_event(args={}):
    """
    破坏礼物盒时释放音效和粒子效果
    """
    if is_kaleidoscope_gift_box(args["fullName"]):
        player_id = args['playerId']
        comp = serverApi.GetEngineCompFactory().CreateCommand(levelId)
        comp.SetCommand("/playsound firework.blast @e[type=player, rm=0, r=16] {} {} {} 1 {}"
                        .format(args["x"], args["y"], args["z"], 1.5), player_id)
        for i in range(3):
            comp.SetCommand("/particle minecraft:totem_particle {} {} {}"
                            .format(args["x"], args["y"] + 1, args["z"]), player_id)


@Listen(Events.ServerBlockUseEvent)
def server_block_use_event(args={}):
    """
    抽奖机和玩偶的右键事件触发
    """
    block_name = args["blockName"]
    if is_kaleidoscope_items(block_name):
        # 礼物盒没有右键触发
        if is_kaleidoscope_gift_box(block_name):
            return

        # 数据获取
        engine_comp = serverApi.GetEngineCompFactory()
        player_id = args['playerId']
        extra_data = engine_comp.CreateModAttr(player_id)
        timestamp = time.time()

        # 冷却时间为 0.5 秒
        if extra_data.GetAttr(COOLDOWN_KEY) and timestamp - extra_data.GetAttr(COOLDOWN_KEY) < 0.5:
            return
        extra_data.SetAttr(COOLDOWN_KEY, timestamp, False, False)

        # 触发抽奖机和礼物盒
        if is_kaleidoscope_doll_machine(block_name):
            on_use_doll_machine(args, engine_comp, player_id)
        else:
            on_click_doll(args, engine_comp, player_id)


def on_click_doll(args, engine_comp, player_id):
    pitch = random.random() * 0.5 + 0.75
    comp = engine_comp.CreateCommand(levelId)
    comp.SetCommand("/playsound kaleidoscope_doll.block.duck_toy @e[type=player, rm=0, r=16] {} {} {} 1 {}"
                    .format(args["x"], args["y"], args["z"], pitch), player_id)


def on_use_doll_machine(args, engine_comp, player_id):
    item_comp = engine_comp.CreateItem(player_id)
    carried_item = item_comp.GetPlayerItem(ItemPosType.CARRIED)
    # 目前为钻石才能抽奖
    if carried_item and carried_item["newItemName"] == "minecraft:diamond":
        carried_item["count"] = carried_item["count"] - 1
        item_comp.SetEntityItem(ItemPosType.CARRIED, carried_item)
        gift_name = get_random_gift()
        item_gift = {
            "newItemName": gift_name,
            "count": 1, 'auxValue': 0
        }
        item_comp.SpawnItemToPlayerInv(item_gift, player_id)
        comp = serverApi.GetEngineCompFactory().CreateCommand(levelId)
        comp.SetCommand("/playsound break.large_amethyst_bud @e[type=player, rm=0, r=16] {} {} {} 1 1.5"
                        .format(args["x"], args["y"], args["z"]), player_id)
        comp.SetCommand("/particle minecraft:crop_growth_area_emitter {} {} {}"
                        .format(args["x"], args["y"] + 1, args["z"]), player_id)


def get_random_gift():
    random_count = random.randint(0, 2)
    gift_name = "kaleidoscope_doll:purple_doll_gift_box"
    if random_count == 0:
        gift_name = "kaleidoscope_doll:green_doll_gift_box"
    elif random_count == 1:
        gift_name = "kaleidoscope_doll:yellow_doll_gift_box"
    return gift_name
