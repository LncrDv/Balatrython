import pygame as pg
import helper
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

# -- Update Screen --
def UIDrawToInternalScreen():
    screen.fill((255-27, 255-112, 255-50))
def UIShowScreen():
    UIDrawToInternalScreen()
    window.fill((0, 0, 0))
    scaled, pos = helper.ScaleSurface(screen, window.get_size())
    window.blit(scaled, pos)
    pg.display.flip()
    clock.tick(60)