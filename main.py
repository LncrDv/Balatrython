import inRound, inShop
import input
import pygame as pg
pg.init()
running = True
isInRound = True
while running:
    input.GetEvents()
    if isInRound:
        inRound.UIShowScreen()
        inRound.CardSelectLogic()
    else:
        inShop.UIShowScreen()