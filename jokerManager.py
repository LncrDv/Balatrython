import random
import pygame as pg

from jokers import collectionJokers, Joker
# -- Sprites --
JOKER_ATLAS_IMAGE = pg.image.load("resources/textures/Jokers.png")
class SpriteAtlas:
    def __init__(self, surface, tile_w, tile_h):
        self.surface = surface
        self.tile_w = tile_w
        self.tile_h = tile_h

    def get(self, x, y):
        rect = pg.Rect(
            x * self.tile_w,
            y * self.tile_h,
            self.tile_w,
            self.tile_h
        )
        return self.surface.subsurface(rect)
JOKER_W = 71
JOKER_H = 95
JOKER_SCALE = 2.5
JOKER_ATLAS = SpriteAtlas(JOKER_ATLAS_IMAGE, JOKER_W, JOKER_H)

#Example of a Joker
#joker_jimbo = Joker("Jimbo",(0,0),{"plusMult" : 4})
#joker_jimbo.describe()

# -- Game --

print(joker.describe() for joker in collectionJokers.values())
equippedJokers = []
askForSeed = False
if askForSeed:
    random.seed(input("Seed : "))

def GenerateRandomJokers(n):
    global equippedJokers
    equippedJokers = []
    for _ in range(n):
        randomJoker = random.choice(list(collectionJokers.values()))
        while randomJoker in equippedJokers:
            randomJoker = random.choice(list(collectionJokers.values()))
        equippedJokers.append(randomJoker)

    for joker in equippedJokers:
        print("Equipped Joker : ", joker.name)

# def ApplyJoker(slot: int):
#     joker = equippedJokers[slot]
#     for modifier, modifierValue in joker.modifiers.items():

#         if modifier in ("active", "debuffed") and modifierValue is True:
#             return

#         if modifier == "conditionnal":
#             for condition, conditionValue in modifierValue.items():
#                 match condition:
#                     case "requireHandOfType":
#                         if conditionValue not in roundManager.currentHand_handTypes:
#                             # print(roundManager.currentHand_handTypes)
#                             # print(f'''Joker "{joker.name}" did not fulfill condition : {condition} = {conditionValue} !''')
#                             return
#                     case "requireCardOfSuit":

#                         condAffectDomain = joker.modifiers[modifier]["conditionAffectDomain"]

#                         joker.modifiers[condAffectDomain] = 0

#                         for card in roundManager.playedHand:
#                             if card.suit == conditionValue:
#                                 joker.modifiers[condAffectDomain] += joker.modifiers[modifier]["increment"]



#         match modifier:
#             case "plusMult":
#                 if modifierValue == 0:
#                     return
#                 roundManager.UpdateScore(_plusMult=modifierValue)

#                 # Joker-only visual
#                 ui_state.floatingTexts.append(
#                     ui_state.FloatingText(
#                         f"+{modifierValue}",
#                         (slot, 10),
#                         (255, 0, 0),
#                         1
#                     )
#                 )

#             case "plusChips":
#                 if modifierValue == 0:
#                     return
#                 roundManager.UpdateScore(_plusChips=modifierValue)

#                 # Joker-only visual
#                 ui_state.floatingTexts.append(
#                     ui_state.FloatingText(
#                         f"+{modifierValue}",
#                         (slot, 10),
#                         (0, 0, 255),
#                         1
#                     )
#                 )

# def ApplyJokerEffects():
#     global equippedJokers
#     for i in range(len(equippedJokers)):
#         ApplyJoker(i)

GenerateRandomJokers(5)
