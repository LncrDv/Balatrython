import pygame as pg, random
import helper
import jokerManager, handTypesManager
import cards
import input
maxHandSize = 8     #Max size of hand
currentHandSize = 0       #Current size of hand

currentHand = []    #Cards in hand
currentHand_handTypes = []
currentHand_bestHandType = "None"


cardYOffset = [0 for _ in range(currentHandSize)]

cardSelectionRect = []
#region Hand

CARD_SORT_ORDER = {
    'Ace': 14,
    'King': 13,
    'Queen': 12,
    'Jack': 11,
    '10': 10,
    '9': 9,
    '8': 8,
    '7': 7,
    '6': 6,
    '5': 5,
    '4': 4,
    '3': 3,
    '2': 2
}
def card_sort_value(card):
    """Return a numeric value for sorting cards descending (Ace high)."""
    # card.value might be int or str
    val = str(card.value)  # convert everything to string to match dictionary keys
    return CARD_SORT_ORDER[val]

#-- Deck logic --
fullDeck = []
currentDeck = []
def Create52CardDeck():
    global fullDeck
    global currentDeck
    fullDeck = []
    
    
    def_plusChips_value = [2,3,4,5,6,7,8,9,10,10,10,10,11]
    def_plusMult_value = [0,0,0,0,0,0,0,0,0,0,0,0,0]

    for suit in cards.CARD_SUITS:
        for value in cards.CARD_VALUES:
            fullDeck.append(cards.Card(
                value,
                suit,
                "None",
                "None",
                "None",
                "None",
                False,
                def_plusChips_value[cards.CARD_VALUES.index(value)],
                def_plusMult_value[cards.CARD_VALUES.index(value)]
                ))


    fullDeck.reverse()
    currentDeck = fullDeck.copy()
Create52CardDeck()
# -- Drawing Hand logic --

def DrawXAdditionnalCards(numberOfAdditionnalCards):
    global currentHandSize, currentHand, cardYOffset

    for _ in range(numberOfAdditionnalCards):
        if len(currentDeck) > 0:
            idx = random.randint(0, len(currentDeck) - 1)
            new_card = currentDeck.pop(idx)
            currentHand.append(new_card)
            cardYOffset.append(0)
        else:
            print("Deck is empty!")

    currentHandSize = len(currentHand)

    # Sort descending (Ace first)
    currentHand.sort(key=card_sort_value, reverse=True)
def DrawFullHand(_handSize = maxHandSize):

    DrawXAdditionnalCards(_handSize - currentHandSize)      #Calcul du n de cartes qui faut pour compléter la main


DrawFullHand()

# -- Selection Logic --
selectedCards = []
CARD_SELECTION_LIMIT = 5

currentHand_handTypes = None
currentHand_bestHandType = None

def SelectCard(_card):
    slot = currentHand.index(_card)
    UISelectCard(slot)
    selectedCards.append(_card)
    
def DeselectCard(_card):
    try:
        slot = currentHand.index(_card)
        UIDeselectCard(slot)
        selectedCards.remove(_card)
    except ValueError:
        print(_card.name, "is not selected")


def DeselectAllCards():
    for _ in range(len(selectedCards)):
        #Discard at index 0 bc else index error
        DeselectCard(selectedCards[0])

def OnCardSelection(_card):
    global selectedCardsIndexes

    if _card in selectedCards:
        #Deselect a card bc already selected
        DeselectCard(_card)
    else:
        #Failsafe to prevent over-selecting
        if len(selectedCards) >= CARD_SELECTION_LIMIT:
            return
        #Select a card bc not already selected
        SelectCard(_card)

def CardSelectLogic():
    global currentHand_bestHandType, currentHand_handTypes
    #Mouse inputs
    if input.lmb:
        mousePos = pg.mouse.get_pos()
        mouseScreenPos = helper.WindowToScreenPos(mousePos, screen, window)

        for cardRect in reversed(cardSelectionRect):

            if cardRect.collidepoint(mouseScreenPos):

                #print(f"On card ! : {handManager.currentHand[ui.cardSelectionRect.index(cardRect)].name}")
                OnCardSelection(currentHand[cardSelectionRect.index(cardRect)])

                break
            #else:
                #print(f"Boowomp : {handManager.currentHand[i].name}")
    elif input.rmb:
        DeselectAllCards()

    #Hand score
    #Determine hand types in hand
    currentHand_handTypes = handTypesManager.DetermineHandTypes(selectedCards, CARD_SELECTION_LIMIT)
    #Determine best hand type from hand types
    currentHand_bestHandType = handTypesManager.DetermineBestHandType(currentHand_handTypes)
    #print(f'''Best hand type : {currentHand_bestHandType} with value {handTypesManager.handTypes[currentHand_bestHandType]["default"]["chips"]} chips and {handTypesManager.handTypes[currentHand_bestHandType]["default"]["mult"]} mult''')

        

#endregion



#region UI
# -- Default Window --


DEFAULT_WINDOW_SIZE_X = 1280
DEFAULT_WINDOW_SIZE_Y = 720
DEFAULT_SCREEN_SIZE_X = 1920
DEFAULT_SCREEN_SIZE_Y = 1080

window = pg.display.set_mode((DEFAULT_WINDOW_SIZE_X, DEFAULT_WINDOW_SIZE_Y), pg.RESIZABLE)
screen = pg.Surface((DEFAULT_SCREEN_SIZE_X, DEFAULT_SCREEN_SIZE_Y))
clock = pg.time.Clock()

scaleX = screen.get_size()[0] / DEFAULT_WINDOW_SIZE_X
scaleY = screen.get_size()[1] / DEFAULT_WINDOW_SIZE_Y

def ScaleSurface(surface, window_size):
    win_w, win_h = window_size
    surf_w, surf_h = surface.get_size()

    scale = min(win_w / surf_w, win_h / surf_h)

    scaled_w = int(surf_w * scale)
    scaled_h = int(surf_h * scale)

    scaled_surface = pg.transform.smoothscale(
        surface, (scaled_w, scaled_h)
    )

    x = (win_w - scaled_w) // 2
    y = (win_h - scaled_h) // 2

    return scaled_surface, (x, y)

# -- Draw Jokers --
JOKER_ZONE_LEFTX = 508
JOKER_ZONE_RIGHTX = 1410
JOKER_TEXT_OFFSET_Y = 140
JOKER_Y_POS = 15

def UIDrawJoker(joker, slot):
    image_joker = jokerManager.JOKER_ATLAS.get(joker.textureCoords[0], joker.textureCoords[1])
    image_joker = pg.transform.smoothscale_by(image_joker, jokerManager.JOKER_SCALE)
    screen.blit(image_joker, (helper.CenterObject(slot, len(jokerManager.equippedJokers), jokerManager.JOKER_W*jokerManager.JOKER_SCALE, 5, JOKER_ZONE_LEFTX, JOKER_ZONE_RIGHTX), JOKER_Y_POS))

def UIDrawJokers():
    for i, joker in enumerate(jokerManager.equippedJokers):
        UIDrawJoker(joker, i)

# -- Draw Cards in hand --
CARD_ZONE_LEFTX = 530
CARD_ZONE_RIGHTX = 1650
CARD_AREA_DEFAULT_POS_Y = 633
CARD_SELECT_OFFSET = -100

def UICreateCardRects(_slot, *layers):
    rects = []
    for layer in layers:
        rects.append(
            screen.blit(
                layer,
                (
                    helper.CenterObject(
                        _slot,
                        currentHandSize,
                        cards.CARD_W * cards.CARD_SCALE,
                        5,
                        CARD_ZONE_LEFTX,
                        CARD_ZONE_RIGHTX
                    ),
                    CARD_AREA_DEFAULT_POS_Y + cardYOffset[_slot]
                )
            )
        )
    return rects

def UIDrawCard(card, slot):
    cardTexCoords = cards.ValueAndSuitToAtlasCoords(card.value, card.suit)
    
    image_enh_bg_card = cards.CARD_BG_ATLAS.get(*cards.ENHANCEMENT_TO_ATLASCOORDS[card.enhancement]) if card.enhancement not in cards.ENHANCEMENT_OVERLAYS else helper.EmptyImage(cards.CARD_W, cards.CARD_H)
    image_card = cards.CARD_ATLAS.get(*cardTexCoords)
    image_enh_over_card = cards.CARD_BG_ATLAS.get(*cards.ENHANCEMENT_TO_ATLASCOORDS[card.enhancement]) if card.enhancement in cards.ENHANCEMENT_OVERLAYS else helper.EmptyImage(cards.CARD_W, cards.CARD_H)
    image_card_seal = cards.CARD_BG_ATLAS.get(*cards.SEAL_TO_ATLASCOORDS[card.seal]) if card.seal != "None" and card.enhancement not in cards.ENHANCEMENT_NO_SEAL else helper.EmptyImage(cards.CARD_W, cards.CARD_H)
    image_card_debuff = cards.CARD_BG_ATLAS.get(7, 0) if card.debuffed else helper.EmptyImage(cards.CARD_W, cards.CARD_H)
    # Scale all
    image_enh_bg_card = pg.transform.smoothscale_by(image_enh_bg_card, cards.CARD_SCALE)
    image_card = pg.transform.smoothscale_by(image_card, cards.CARD_SCALE)
    image_enh_over_card = pg.transform.smoothscale_by(image_enh_over_card, cards.CARD_SCALE)
    image_card_seal = pg.transform.smoothscale_by(image_card_seal, cards.CARD_SCALE)
    image_card_debuff = pg.transform.smoothscale_by(image_card_debuff, cards.CARD_SCALE)

    rects = UICreateCardRects(slot, image_enh_bg_card, image_card, image_enh_over_card, image_card_seal, image_card_debuff)
    cardSelectionRect.append(rects[0])
def UIDrawHand():
    global cardSelectionRect
    cardSelectionRect = []
    for i, card in enumerate(currentHand):
        UIDrawCard(card, i)
def UISelectCard(slot):
    cardYOffset[slot] = CARD_SELECT_OFFSET
def UIDeselectCard(slot):
    cardYOffset[slot] = 0
# -- Update Screen --
def UIDrawToInternalScreen():
    screen.fill((27, 112, 50))
    UIDrawJokers()
    UIDrawHand()

def UIShowScreen():
    UIDrawToInternalScreen()
    window.fill((0, 0, 0))
    scaled, pos = helper.ScaleSurface(screen, window.get_size())
    window.blit(scaled, pos)
    pg.display.flip()
    clock.tick(60)
#endregion