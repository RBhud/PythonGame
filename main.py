from game import *

WIDTH = 883
HEIGHT = 577


class Menu:
    def __init__(self, menu_screen, rows, columns):
        self.menu_screen = simplegui.load_image(menu_screen)
        self.rows = rows
        self.columns = columns
        self.width = self.menu_screen.get_width()
        self.height = self.menu_screen.get_height()
        self.frame_width = self.width / self.columns
        self.frame_height = self.height / self.rows
        self.c = 1
        self.r = 1
        self.position = [WIDTH / 2, HEIGHT / 2]
        self.play_again = False

    def draw(self, canvas):
        dest = (self.width / 2, self.height / 2)
        canvas.draw_image(self.menu_screen, dest, (WIDTH, HEIGHT), self.position, (WIDTH, HEIGHT))


class Mouse:
    def __init__(self):
        self.pos = None
        self.is_there = False

    def play_game_button(self, position):
        self.pos = position
        if (381 <= position[0] <= 521) and (201 <= position[1] <= 273):
            play_game(interaction)

    def add_continue_button(self):
        if self.is_there is False:
            draw_continue_button()
            self.is_there = True
        else:
            pass


mouse = Mouse()


def play_game(interaction):
    frame.set_keydown_handler(kbd.keyDown)
    frame.set_keyup_handler(kbd.keyUp)
    frame.set_draw_handler(interaction.draw)
    frame.set_mouseclick_handler(interaction.get_position)
    mouse.add_continue_button()


def draw_continue_button():
    frame.add_button("Exit", continue_button_handler)


def continue_button_handler():
    frame.set_draw_handler(title_screen.draw)
    frame.set_mouseclick_handler(mouse.play_game_button)
    interaction.initialise_again()


interaction = Interaction(sprite, kbd, maps, countdown, NPCs, fireball, boss_arr)
title_screen_path = os.path.join(os.getcwd(), 'title_screen.png')
title_screen = Menu(title_screen_path, 1, 1)


frame = simplegui.create_frame("Airport Ambush", WIDTH, HEIGHT)
frame.set_draw_handler(title_screen.draw)
frame.set_mouseclick_handler(mouse.play_game_button)
frame.start()
