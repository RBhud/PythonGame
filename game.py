import math
from img_paths import *
from vector import Vector

try:
    import simplegui
except ImportError:
    import SimpleGUICS2Pygame.simpleguics2pygame as simplegui

WIDTH = 883
HEIGHT = 577


class Sprite:
    def __init__(self, forward_sheet, reverse_sheet, forward_attack_sheet, reverse_attack_sheet, walk, reverse_walk,
                 idle_sheet, idle_sheet_reverse, fireball, fireball_reverse, rows, columns, health):
        self.forward_sheet = simplegui.load_image(forward_sheet)
        self.reverse_sheet = simplegui.load_image(reverse_sheet)
        self.forward_attack_sheet = simplegui.load_image(forward_attack_sheet)
        self.reverse_attack_sheet = simplegui.load_image(reverse_attack_sheet)
        self.walk_sheet = simplegui.load_image(walk)
        self.reverse_walk_sheet = simplegui.load_image(reverse_walk)
        self.sheets = [self.walk_sheet, self.reverse_walk_sheet]
        self.idle_sheet = simplegui.load_image(idle_sheet)
        self.idle_sheet_reverse = simplegui.load_image(idle_sheet_reverse)
        self.fireball = simplegui.load_image(fireball)
        self.fireball_reverse = simplegui.load_image(fireball_reverse)
        self.width = self.forward_sheet.get_width()
        self.height = self.forward_sheet.get_height()
        self.rows = rows
        self.columns = columns
        self.lookingRight = True
        self.frame_width = self.width / self.columns
        self.frame_height = self.height / self.rows
        self.c = 1
        self.r = 1
        self.position = [WIDTH / 2, HEIGHT / 2]
        self.reflect = False
        self.spaceClicked = False
        self.health = health
        self.scale = (175, 175)
        self.right = False
        self.left = False
        self.up = False
        self.down = False
        self.slide_vel = 4
        self.slide_done = True
        self.speed = 1
        self.animation_start = False
        self.animation_finished = False
        self.i = 0
        self.shoot = False
        kbd = Keyboard()

    def draw(self, canvas):
        dest = (
            (self.c * self.frame_width) - (self.frame_width / 2),
            (self.r * self.frame_height) - (self.frame_height / 2))
        if not self.reflect:
            self.lookingRight = True
            if self.spaceClicked is False:
                if kbd.down is False and kbd.up is False and kbd.left is False and kbd.right is False:
                    if self.animation_start:
                        self.sprint()
                        canvas.draw_image(self.fireball, dest, (self.frame_width, self.frame_height), self.position,
                                          self.scale)

                        if self.animation_finished:
                            self.animation_start = False
                            self.animation_finished = False
                            self.shoot = True

                        if self.c < self.columns - 1:
                            if self.i % 8 == 0:
                                self.next_frame()
                            self.i += 1
                        else:
                            self.animation_finished = True

                    else:
                        self.idle()
                        canvas.draw_image(self.sheets[0], dest, (self.frame_width, self.frame_height), self.position,
                                          self.scale)

                else:
                    self.animation_start = False
                    canvas.draw_image(self.sheets[0], dest, (self.frame_width, self.frame_height), self.position,
                                      self.scale)
            else:
                self.animation_start = False
                self.attack()
                canvas.draw_image(self.forward_attack_sheet, dest, (self.frame_width, self.frame_height), self.position,
                                  self.scale)
                self.spaceClicked = False
        else:
            self.lookingRight = False
            if self.spaceClicked is False:
                if kbd.down is False and kbd.up is False and kbd.left is False and kbd.right is False:
                    if self.animation_start:
                        self.sprint()
                        canvas.draw_image(self.fireball_reverse, dest, (self.frame_width, self.frame_height),
                                          self.position,
                                          self.scale)
                        if self.animation_finished:
                            self.animation_start = False
                            self.animation_finished = False
                            self.shoot = True

                        if self.c > 1:
                            if self.i % 8 == 0:
                                self.prev_frame()
                            self.i += 1
                        else:
                            self.animation_finished = True

                    else:
                        self.idle()
                        canvas.draw_image(self.sheets[1], dest, (self.frame_width, self.frame_height), self.position,
                                          self.scale)

                else:
                    self.animation_start = False
                    canvas.draw_image(self.sheets[1], dest, (self.frame_width, self.frame_height), self.position,
                                      self.scale)
            else:
                self.animation_start = False
                self.attack()
                canvas.draw_image(self.reverse_attack_sheet, dest, (self.frame_width, self.frame_height), self.position,
                                  self.scale)
                self.spaceClicked = False

    def next_frame(self):
        if self.c < self.columns:
            self.c += 1
        else:
            self.c = 1
            if self.r < self.rows:
                self.r += 1
            else:
                self.r = 1

    def prev_frame(self):
        if self.c > 1:
            self.c -= 1
        else:
            self.c = self.columns
            if self.r > 1:
                self.r -= 1
            else:
                self.r = self.rows

    def moveRight(self):
        self.position[0] += self.speed

    def moveLeft(self):
        self.position[0] -= self.speed

    def moveUp(self):
        self.position[1] -= self.speed

    def moveDown(self):
        self.position[1] += self.speed

    def slip(self, keyboard):
        if keyboard.right != self.right or (not self.slide_done):
            self.slide("right")
            self.slide_done = False

    def slide(self, direction):
        self.slide_vel /= 2
        if direction == "right":
            self.position[0] += self.slide_vel

    def walk(self):
        self.sheets = [self.walk_sheet, self.reverse_walk_sheet]
        self.speed = 1
        self.rows = 1
        self.columns = 6

    def sprint(self):
        self.sheets = [self.forward_sheet, self.reverse_sheet]
        self.speed = 3
        self.rows = 1
        self.columns = 8

    def idle(self):
        self.sheets = [self.idle_sheet, self.idle_sheet_reverse]
        self.speed = 1
        self.rows = 1
        self.columns = 7

    def attack(self):
        self.speed = 1
        self.rows = 1
        self.columns = 8


class Boss:
    def __init__(self, forward_sheet, reverse_sheet, forward_close_attack_sheet, reverse_close_attack_sheet, rows,
                 columns, position, health, sprite):
        self.forward_sheet = simplegui.load_image(forward_sheet)
        self.reverse_sheet = simplegui.load_image(reverse_sheet)
        self.forward_close_attack_sheet = simplegui.load_image(forward_close_attack_sheet)
        self.reverse_close_attack_sheet = simplegui.load_image(reverse_close_attack_sheet)
        self.width = self.forward_sheet.get_width()
        self.height = self.forward_sheet.get_height()
        self.columns = columns
        self.rows = rows
        self.c = 1
        self.r = 1
        self.frame_width = self.width / self.columns
        self.frame_height = self.height / self.rows
        self.position = position
        self.health = health
        self.bullets = []
        self.tick = 0
        self.scale = (175, 175)
        self.sprite = sprite

    def draw(self, canvas):
        dest = (
            (self.c * self.frame_width) - (self.frame_width / 2),
            (self.r * self.frame_height) - (self.frame_height / 2))
        if sprite.position[0] > self.position[0]:
            if (sprite.position[0] <= self.position[0] + 50) and (sprite.position[1] <= self.position[1] + 50) and \
                    (sprite.position[1] >= self.position[1] - 50):
                canvas.draw_image(self.forward_close_attack_sheet, dest, (self.frame_width, self.frame_height),
                                  self.position, self.scale)
            else:
                canvas.draw_image(self.forward_sheet, dest, (self.frame_width, self.frame_height), self.position,
                                  self.scale)
        else:
            if (sprite.position[0] >= self.position[0] - 50) and (sprite.position[1] <= self.position[1] + 50) and \
                    (sprite.position[1] >= self.position[1] - 50):
                canvas.draw_image(self.reverse_close_attack_sheet, dest, (self.frame_width, self.frame_height),
                                  self.position, self.scale)
            else:
                canvas.draw_image(self.reverse_sheet, dest, (self.frame_width, self.frame_height), self.position,
                                  self.scale)
        self.move()

    def next_frame(self):
        if self.c < self.columns:
            self.c += 1
        else:
            self.c = 1
            if self.r < self.rows:
                self.r += 1
            else:
                self.r = 1

    def move(self):
        if self.position[0] < self.sprite.position[0] - 45:
            self.position[0] += 1
        elif self.position[0] > self.sprite.position[0] + 45:
            self.position[0] -= 1
        if self.position[1] < self.sprite.position[1]:
            self.position[1] += 1
        else:
            self.position[1] -= 1

    def prev_frame(self):
        if self.c > 1:
            self.c -= 1
        else:
            self.c = self.columns
            if self.r > 1:
                self.r -= 1
            else:
                self.r = self.rows


class Fireball:
    def __init__(self, charge, rows, columns):
        self.charge = simplegui.load_image(charge)
        self.rows = rows
        self.columns = columns
        self.width = self.charge.get_width()
        self.height = self.charge.get_height()
        self.frame_width = self.width / self.columns
        self.frame_height = self.height / self.rows
        self.click_pos = None
        self.fireballs = []
        self.scale = (100, 100)
        self.tick = 0
        self.player_pos = None
        self.shoot = False

    def set_position(self, position, player_pos):
        self.click_pos = position
        self.player_pos = player_pos

    def draw(self, canvas):
        if self.shoot:
            self.fire()
            self.shoot = False
        for fireball in self.fireballs:
            dest = ((fireball[3] * self.frame_width) - (self.frame_width / 2),
                    (fireball[4] * self.frame_height) - (self.frame_height / 2))
            canvas.draw_image(self.charge, dest, (self.frame_width, self.frame_height), fireball[0], self.scale,
                              fireball[5])
            if self.tick % 5 == 0:
                fireball[0][0] += fireball[1]
                fireball[0][1] += fireball[2]
            if self.tick % 10 == 0:
                self.next_frame(fireball)
        self.tick += 1

    def next_frame(self, fireball):
        if fireball[3] < self.columns:
            fireball[3] += 1
        else:
            self.fireballs.remove(fireball)

    def fire(self):
        x_vel = (self.click_pos[0] - self.player_pos[0])
        y_vel = (self.click_pos[1] - self.player_pos[1])
        vel_scale = math.sqrt((x_vel ** 2) + (y_vel ** 2)) / 20
        x_vel /= vel_scale
        y_vel /= vel_scale
        x = self.player_pos[0]
        y = self.player_pos[1]

        if self.click_pos[0] > self.player_pos[0] and self.click_pos[1] <= self.player_pos[1]:
            adjacent = self.click_pos[0] - self.player_pos[0]
            a = self.click_pos[0] - self.player_pos[0]
            b = self.click_pos[1] - self.player_pos[1]
            hypotenuse = math.sqrt(a ** 2 + b ** 2)
            angle = (2 * math.pi) - math.acos(adjacent / hypotenuse)

        elif self.click_pos[0] > self.player_pos[0] and self.click_pos[1] > self.player_pos[1]:
            adjacent = self.click_pos[0] - self.player_pos[0]
            a = self.click_pos[0] - self.player_pos[0]
            b = self.click_pos[1] - self.player_pos[1]
            hypotenuse = math.sqrt(a ** 2 + b ** 2)
            angle = math.acos(adjacent / hypotenuse)

        elif self.click_pos[0] < self.player_pos[0] and self.click_pos[1] < self.player_pos[1]:
            adjacent = self.player_pos[0] - self.click_pos[0]
            a = self.click_pos[0] - self.player_pos[0]
            b = self.click_pos[1] - self.player_pos[1]
            hypotenuse = math.sqrt(a ** 2 + b ** 2)
            angle = math.pi + math.acos(adjacent / hypotenuse)

        elif self.click_pos[0] < self.player_pos[0] and self.click_pos[1] > self.player_pos[1]:
            adjacent = self.player_pos[0] - self.click_pos[0]
            a = self.click_pos[0] - self.player_pos[0]
            b = self.click_pos[1] - self.player_pos[1]
            hypotenuse = math.sqrt(a ** 2 + b ** 2)
            angle = math.pi - math.acos(adjacent / hypotenuse)

        new_fireball = [[x, y], x_vel, y_vel, 1, 1, angle]
        if len(self.fireballs) == 0:
            self.fireballs.append(new_fireball)


class Enemy:
    def __init__(self, forward_sheet, reverse_sheet, forward_close_attack_sheet, reverse_close_attack_sheet, rows,
                 columns, position, health):
        self.forward_sheet = simplegui.load_image(forward_sheet)
        self.reverse_sheet = simplegui.load_image(reverse_sheet)
        self.forward_close_attack_sheet = simplegui.load_image(forward_close_attack_sheet)
        self.reverse_close_attack_sheet = simplegui.load_image(reverse_close_attack_sheet)
        self.width = self.forward_sheet.get_width()
        self.height = self.forward_sheet.get_height()
        self.columns = columns
        self.rows = rows
        self.c = 1
        self.r = 1
        self.frame_width = self.width / self.columns
        self.frame_height = self.height / self.rows
        self.position = position
        self.health = health
        self.bullets = []
        self.tick = 0
        self.scale = (175, 175)

    def draw(self, canvas):
        dest = (
            (self.c * self.frame_width) - (self.frame_width / 2),
            (self.r * self.frame_height) - (self.frame_height / 2))
        if sprite.position[0] > self.position[0]:
            if (sprite.position[0] <= self.position[0] + 50) and (sprite.position[1] <= self.position[1] + 50) and \
                    (sprite.position[1] >= self.position[1] - 50):
                canvas.draw_image(self.forward_close_attack_sheet, dest, (self.frame_width, self.frame_height),
                                  self.position, self.scale)
            else:
                canvas.draw_image(self.forward_sheet, dest, (self.frame_width, self.frame_height), self.position,
                                  self.scale)
        else:
            if (sprite.position[0] >= self.position[0] - 50) and (sprite.position[1] <= self.position[1] + 50) and \
                    (sprite.position[1] >= self.position[1] - 50):
                canvas.draw_image(self.reverse_close_attack_sheet, dest, (self.frame_width, self.frame_height),
                                  self.position, self.scale)
            else:
                canvas.draw_image(self.reverse_sheet, dest, (self.frame_width, self.frame_height), self.position,
                                  self.scale)

        for bullet in self.bullets:
            self.shoot_bullet(canvas, bullet)
            bullet[0] += bullet[2]
            bullet[1] += bullet[3]
            if bullet[0] >= WIDTH:
                self.bullets.remove(bullet)
            elif bullet[0] <= 0:
                self.bullets.remove(bullet)
            elif bullet[1] <= 0:
                self.bullets.remove(bullet)
            elif bullet[1] >= HEIGHT:
                self.bullets.remove(bullet)

    def next_frame(self):
        if self.c < self.columns:
            self.c += 1
        else:
            self.c = 1
            if self.r < self.rows:
                self.r += 1
            else:
                self.r = 1

    def add_bullet(self, player_pos):
        if (self.tick % 4 == 0) and (self.tick < 17):
            self.next_frame()
        if self.tick % 120 == 0:
            x_vel = (player_pos[0] - self.position[0])
            y_vel = (player_pos[1] - self.position[1])
            vel_scale = math.sqrt((x_vel ** 2) + (y_vel ** 2)) / 5
            x_vel /= vel_scale
            y_vel /= vel_scale
            enemy_pos_x = self.position[0] + 10
            enemy_pos_y = self.position[1] + 10
            new_bullet = [enemy_pos_x, enemy_pos_y, x_vel, y_vel]
            self.bullets.append(new_bullet)
            self.tick = 0
        self.tick += 1

    def prev_frame(self):
        if self.c > 1:
            self.c -= 1
        else:
            self.c = self.columns
            if self.r > 1:
                self.r -= 1
            else:
                self.r = self.rows

    def shoot_bullet(self, canvas, bullet):
        canvas.draw_circle((bullet[0], bullet[1]), 4, 1, "#AF9B60", "#AF9B60")


class NPC:
    def __init__(self, sheet, rows, columns, position, scale):
        self.sheet1 = simplegui.load_image(sheet[0])
        self.sheet2 = simplegui.load_image(sheet[1])
        self.sheet3 = simplegui.load_image(sheet[2])
        self.rows = rows
        self.columns = columns
        self.c = 1
        self.r = 1
        self.i = 0
        self.width = self.sheet1.get_width()
        self.height = self.sheet1.get_height()
        self.frame_width = self.width / self.columns
        self.frame_height = self.height / self.rows
        self.position = list(position)
        self.scale = scale
        self.tied = True

    def draw(self, canvas):
        if self.tied is True:
            if self.i % 200 < 160:
                dest = (
                    (self.c * self.frame_width) - (self.frame_width / 2),
                    (self.r * self.frame_height) - (self.frame_height / 2))
                canvas.draw_image(self.sheet1, dest, (self.frame_width, self.frame_height), self.position,
                                  self.scale)
            else:
                dest = (
                    (self.c * self.frame_width) - (self.frame_width / 2),
                    (self.r * self.frame_height) - (self.frame_height / 2))
                canvas.draw_image(self.sheet2, dest, (self.frame_width, self.frame_height), self.position,
                                  self.scale)
        else:
            dest = (
                (self.c * self.frame_width) - (self.frame_width / 2),
                (self.r * self.frame_height) - (self.frame_height / 2))
            canvas.draw_image(self.sheet3, dest, (self.frame_width, self.frame_height), self.position,
                              self.scale)
        self.i += 1

    def next_frame(self):
        if self.c < self.columns:
            self.c += 1
        else:
            self.c = 1
            if self.r < self.rows:
                self.r += 1
            else:
                self.r = 1

    def prev_frame(self):
        if self.c > 1:
            self.c -= 1
        else:
            self.c = self.columns
            if self.r > 1:
                self.r -= 1
            else:
                self.r = self.rows


class Map:
    def __init__(self, map_image, rows, columns):
        self.map_image = simplegui.load_image(map_image)
        self.rows = rows
        self.columns = columns
        self.width = self.map_image.get_width()
        self.height = self.map_image.get_height()
        self.frame_width = self.width / self.columns
        self.frame_height = self.height / self.rows
        self.c = 1
        self.r = 3
        self.position = [WIDTH / 2, HEIGHT / 2]
        self.minimap_pos = [WIDTH - 100, HEIGHT - 500]
        self.z = False

    def draw(self, canvas):
        dest = (
            (self.c * self.frame_width) - (self.frame_width / 2),
            (self.r * self.frame_height) - (self.frame_height / 2))
        canvas.draw_image(self.map_image, dest, (self.frame_width, self.frame_height), self.position, (WIDTH, HEIGHT))
        if self.z is True:
            canvas.draw_image(self.map_image, (self.width / 2, self.height / 2), (WIDTH, HEIGHT), self.minimap_pos,
                              (WIDTH - 700, HEIGHT - 450))
            canvas.draw_line((WIDTH - 191, HEIGHT - 436), (WIDTH - 191, HEIGHT - 563.5), 1, 'Red')
            canvas.draw_line((WIDTH - 9, HEIGHT - 436), (WIDTH - 9, HEIGHT - 563.5), 1, 'Red')
            canvas.draw_line((WIDTH - 190, HEIGHT - 563.5), (WIDTH - 10, HEIGHT - 563.5), 1, 'Red')
            canvas.draw_line((WIDTH - 190, HEIGHT - 436), (WIDTH - 10, HEIGHT - 436), 1, 'Red')

    def check_map(self, image):
        if 1 <= self.c <= 3:
            if image.position[0] >= WIDTH:
                self.c += 1
                image.position[0] = 10
            elif image.position[0] <= 10:
                self.c -= 1
                image.position[0] = WIDTH
        if self.c == 0 or self.c == 4:
            if self.c == 0:
                self.c += 1
                image.position[0] = 10
            elif self.c == 4:
                self.c -= 1
                image.position[0] = WIDTH
        if 1 <= self.r <= 3:
            if image.position[1] >= 528.5:
                self.r += 1
                image.position[1] = 0
            elif image.position[1] <= 0:
                self.r -= 1
                image.position[1] = 528.5

        if self.r == 0 or self.r == 4:
            if self.r == 0:
                self.r += 1
                image.position[1] = 0
            elif self.r == 4:
                self.r -= 1
                image.position[1] = 528.5


class Wall:
    def __init__(self, x, y, x1, y1, border, color, lock):
        self.x = x
        self.y = y
        self.x1 = x1
        self.y1 = y1
        self.border = border
        self.color = color
        self.normal = Vector(1, 0)
        self.lock = lock

    def draw(self, canvas):
        canvas.draw_line((self.x, self.y),
                         (self.x1, self.y1),
                         self.border * 2 + 1,
                         self.color)

    def hit(self, sprite, wall):
        posX = sprite.position[0]
        posY = sprite.position[1]

        x = wall.x
        y = wall.y
        x1 = wall.x1
        y1 = wall.y1

        if x == x1:
            sensitivity = 10
            if sensitivity >= x - posX >= -sensitivity:
                if posY + sensitivity > min(y, y1) and posY - sensitivity < max(y, y1):
                    return True
            else:
                return False
        elif y == y1:
            sensitivity = sprite.frame_height / 4
            if sensitivity >= y - posY >= -sensitivity:
                if posX + sensitivity > min(x, x1) and posX - sensitivity < max(x, x1):
                    return True
            else:
                return False
        else:
            print("ERROR: Wall is neither Horizontal nor Vertical !")
            return False

    def lockedLeft(self):
        if self.lock != "L":
            return True
        else:
            if self.hit(sprite, self):
                return False
            else:
                return True

    def lockedRight(self):
        if self.lock != "R":
            return True
        else:
            if self.hit(sprite, self):
                return False
            else:
                return True

    def lockedUp(self):
        if self.lock != "U":
            return True
        else:
            if self.hit(sprite, self):
                return False
            else:
                return True

    def lockedDown(self):
        if self.lock != "D":
            return True
        else:
            if self.hit(sprite, self):
                return False
            else:
                return True


class Keyboard:
    def __init__(self):
        self.right = False
        self.left = False
        self.up = False
        self.down = False
        self.space = False
        self.z = False
        self.s = False

    def keyDown(self, key):
        if key == simplegui.KEY_MAP['right']:
            self.right = True
        if key == simplegui.KEY_MAP['left']:
            self.left = True
        if key == simplegui.KEY_MAP['up']:
            self.up = True
        if key == simplegui.KEY_MAP['down']:
            self.down = True
        if key == simplegui.KEY_MAP['space']:
            self.space = True
        if key == simplegui.KEY_MAP['z']:
            self.z = True
        if key == simplegui.KEY_MAP['s']:
            self.s = True

    def keyUp(self, key):
        if key == simplegui.KEY_MAP['right']:
            self.right = False
        if key == simplegui.KEY_MAP['left']:
            self.left = False
        if key == simplegui.KEY_MAP['up']:
            self.up = False
        if key == simplegui.KEY_MAP['down']:
            self.down = False
        if key == simplegui.KEY_MAP['space']:
            self.space = False
        if key == simplegui.KEY_MAP['z']:
            self.z = False
        if key == simplegui.KEY_MAP['s']:
            self.s = False


class Countdown:
    CLOCK_TEXT_SIZE = 30
    CLOCK_TEXT_COLOR = "red"

    def __init__(self, pos, duration):
        self.pos = pos
        self.time_left = duration
        self.timer = simplegui.create_timer(1000, self.tick)
        self.end_time = 0

    def start(self):
        self.timer.start()

    def tick(self):
        if self.time_left > 0:
            self.time_left -= 1
        else:
            if self.end_time == 0:
                self.timer.stop()

    def draw(self, canvas):
        canvas.draw_text(str(self.time_left),
                         self.pos.get_p(),
                         self.CLOCK_TEXT_SIZE,
                         self.CLOCK_TEXT_COLOR,
                         "sans-serif")

    def is_finished(self):
        return self.time_left == 0

    def finish_timer(self):
        self.end_time += self.time_left
        self.time_left = 0

    def set_time(self, time):
        self.time_left += time


class Interaction:
    def __init__(self, sprite, keyboard, map, countdown, NPCs, fireball, boss_arr):
        self.boss = [Boss(boss_forward_path, boss_reverse_path, boss_forward_attack_path, boss_reverse_attack_path,
                          1, 8, [695, 108], 20, sprite)]
        self.boss_arr = []
        self.boss_killed = False
        self.fireball = fireball
        self.sprite = sprite
        self.keyboard = keyboard
        self.map = map
        self.countdown = countdown
        self.countdown.start()
        self.i = 0
        self.NPCs = NPCs
        self.close_attack = False
        self.boss_enemies = self.generate_boss_enemies()
        self.enemy_indexes = self.generate_enemies()
        self.door = Wall(0, 5, WIDTH, 5, 2, 'red', "U")
        self.wall_indexes = self.generate_walls()
        self.sr = 0
        self.sl = 0
        self.su = 0
        self.sd = 0
        self.saved = False
        self.time = 0
        self.restarted = False
        self.health_display = False
        self.been_hit = False

    def initialise_again(self):
        self.boss = self.generate_boss()
        self.boss_arr = []
        self.boss_killed = False
        self.countdown.time_left = 300
        self.countdown.start()
        self.i = 0
        self.NPCs = self.generate_NPCs()
        self.close_attack = False
        self.enemy_indexes = self.generate_enemies()
        self.boss_enemies = self.generate_boss_enemies()
        self.door = Wall(0, 5, WIDTH, 5, 2, 'red', "U")
        self.wall_indexes = self.generate_walls()
        self.sr = 0
        self.sl = 0
        self.su = 0
        self.sd = 0
        self.saved = False
        self.time = 0
        self.restarted = False
        self.health_display = False
        self.been_hit = False
        self.sprite.health = 50
        self.map.r = 3
        self.map.c = 1
        self.sprite.position = [WIDTH / 2, HEIGHT / 2]

    def generate_enemies(self):
        enemy1 = [Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [608, 25], 1),
                  Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [840, 25], 1)]
        enemy2 = [Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [150, 135], 1),
                  Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [380, 145], 1),
                  Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [527, 355], 1)]
        enemy3 = []
        enemy4 = [Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [235, 40], 1),
                  Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [550, 275], 1)]
        enemy5 = [Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [150, 300], 1),
                  Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [600, 400], 1),
                  Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [500, 100], 1)]
        enemy6 = [Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [250, 100], 1),
                  Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [600, 100], 1)]
        enemy7 = []
        enemy8 = [Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [80, 30], 1),
                  Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [630, 420], 1)]
        enemy9 = [Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [50, 180], 1),
                  Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [450, 430], 1),
                  Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                        reverse_close_attack_img_path, 1, 4, [700, 350], 1)]
        self.enemy_indexes = [enemy1, enemy2, enemy3, enemy4, enemy5, enemy6, enemy7, enemy8, enemy9]
        return self.enemy_indexes

    def generate_walls(self):
        wall1 = [Wall(WIDTH, HEIGHT - 50, 365, HEIGHT - 50, 2, 'red', "D"),
                 Wall(0, HEIGHT - 50, 225, HEIGHT - 50, 2, 'red', "D"), Wall(0, 95, 515, 95, 2, 'red', "U"),
                 Wall(530, 95, 530, 0, 2, 'red', "L"), Wall(655, 95, 655, 0, 2, 'red', "R"),
                 Wall(670, 95, 765, 95, 2, 'red', "U"), Wall(780, 100, 780, 0, 2, 'red', "L"),
                 Wall(WIDTH, 175, WIDTH - 85, 175, 2, 'red', "D"),
                 Wall(WIDTH - 85, 190, WIDTH - 85, HEIGHT, 2, 'red', "R"),
                 Wall(WIDTH - 5, 190, WIDTH - 5, 0, 2, 'red', "R")]
        wall2 = [Wall(445, HEIGHT - 140, 445, HEIGHT, 2, 'red', "R"), Wall(110, 70, 110, 435, 2, 'red', "R"),
                 Wall(280, 0, 280, 190, 2, 'red', "R"), Wall(480, 70, 480, 300, 2, 'red', "R"),
                 Wall(840, 0, 840, 400, 2, 'red', "R"), Wall(600, 350, 600, HEIGHT, 2, 'red', "R"),
                 Wall(620, 400, 620, HEIGHT, 2, 'red', "L"), Wall(50, 0, 50, HEIGHT, 2, 'red', "L"),
                 Wall(220, 70, 220, 250, 2, 'red', "L"), Wall(410, 0, 410, 190, 2, 'red', "L"),
                 Wall(770, 70, 770, 300, 2, 'red', "L"), Wall(530, HEIGHT - 180, 530, HEIGHT - 250, 2, 'red', "L"),
                 Wall(370, HEIGHT - 140, 370, HEIGHT - 190, 2, 'red', "L"),
                 Wall(370, HEIGHT, 370, HEIGHT - 100, 2, 'red', "L"), Wall(220, 235, 480, 235, 2, 'red', "D"),
                 Wall(110, 75, 220, 75, 2, 'red', "D"), Wall(480, 75, 770, 75, 2, 'red', "D"),
                 Wall(0, 485, 350, 485, 2, 'red', "D"), Wall(425, 450, 600, 450, 2, 'red', "D"),
                 Wall(620, 350, WIDTH, 350, 2, 'red', "D"), Wall(615, 370, WIDTH, 370, 2, 'red', "U"),
                 Wall(115, HEIGHT - 150, 360, HEIGHT - 150, 2, 'red', "U"), Wall(280, 175, 415, 175, 2, 'red', "U"),
                 Wall(0, 25, WIDTH, 25, 2, 'red', "U"), Wall(540, HEIGHT - 285, 770, HEIGHT - 285, 2, 'red', "U"),
                 Wall(360, HEIGHT - 190, 540, HEIGHT - 190, 2, 'red', "U"),
                 Wall(700, HEIGHT - 50, 800, HEIGHT - 50, 2, 'red', "D"),
                 Wall(600, HEIGHT - 50, 450, HEIGHT - 50, 2, 'red', "D"),
                 Wall(0, HEIGHT - 50, 360, HEIGHT - 50, 2, 'red', "D"),
                 Wall(WIDTH - 5, 0, WIDTH - 5, HEIGHT, 2, 'red', "R"),
                 Wall(5, 0, 5, HEIGHT, 2, 'red', "L")]
        wall3 = [Wall(780, 88, 780, 562, 2, 'red', "R"), Wall(501, 56, 780, 56, 2, 'red', "U"),
                 Wall(501, 15, 501, 88, 2, 'red', "R"), Wall(665, 246, 665, 110, 2, 'red', "L"),
                 Wall(563, 246, 563, 110, 2, 'red', "R"), Wall(564, 135, 666, 135, 2, 'red', "D"),
                 Wall(564, 222, 664, 222, 2, 'red', "U"),
                 Wall(434, 364, 538, 364, 2, 'red', "D"), Wall(434, 372, 434, 508, 2, 'red', "R"),
                 Wall(434, 489, 536, 489, 2, 'red', "U"), Wall(535, 509, 535, 372, 2, 'red', "L"),
                 Wall(155, 366, 155, 502, 2, 'red', "L"), Wall(53, 367, 53, 503, 2, 'red', "R"),
                 Wall(53, 360, 154, 360, 2, 'red', "D"),
                 Wall(53, 483, 154, 483, 2, 'red', "U"), Wall(5, 16, 5, 567, 2, 'red', "L"),
                 Wall(5, 533, WIDTH, 533, 2, 'red', "D"), Wall(5, 200, 249, 200, 2, 'red', "U"),
                 Wall(253, 145, 442, 145, 2, 'red', "U"), Wall(254, 146, 254, 199, 2, 'red', "L"),
                 Wall(441, 144, 441, 18, 2, 'red', "L"), Wall(441, 0, 501, 0, 2, 'red', "U")]
        wall4 = [Wall(WIDTH, 5, 365, 5, 2, 'red', "U"), Wall(0, 5, 225, 5, 2, 'red', "U"),
                 Wall(WIDTH - 5, 200, WIDTH - 5, 0, 2, 'red', "R"),
                 Wall(WIDTH - 5, 295, WIDTH - 5, HEIGHT, 2, 'red', "R"),
                 Wall(0, 310, WIDTH, 310, 2, 'red', "D"), Wall(730, 355, 730, 160, 2, 'red', "L"),
                 Wall(430, 355, 430, 160, 2, 'red', "L"), Wall(590, 355, 590, 160, 2, 'red', "R"),
                 Wall(290, 355, 290, 160, 2, 'red', "R"), Wall(590, 180, 730, 180, 2, 'red', "D"),
                 Wall(290, 180, 430, 180, 2, 'red', "D"), Wall(180, 355, 180, 70, 2, 'red', "L"),
                 Wall(0, 50, 180, 50, 2, 'red', "D"), Wall(0, 365, WIDTH, 365, 2, 'red', "U")]
        wall5 = [Wall(700, 5, 800, 5, 2, 'red', "U"), Wall(600, 5, 450, 5, 2, 'red', "U"),
                 Wall(0, 5, 360, 5, 2, 'red', "U"), Wall(765.5, 0, 765.5, HEIGHT, 2, 'red', "R"),
                 Wall(785, 0, 785, HEIGHT, 2, 'red', "L"), Wall(5, 295, 5, HEIGHT, 2, 'red', "L"),
                 Wall(5, 200, 5, 0, 2, 'red', "L")]
        wall6 = [Wall(0, 5, 235, 5, 2, 'red', "U"), Wall(580, 5, WIDTH, 5, 2, 'red', "U"), self.door]
        wall7 = [Wall(WIDTH - 5, 110, WIDTH - 5, 0, 2, 'red', "R"),
                 Wall(WIDTH - 5, 255, WIDTH - 5, HEIGHT, 2, 'red', "R")]
        wall8 = [Wall(785, 0, 785, HEIGHT, 2, 'red', "L"), Wall(765.5, 0, 765.5, HEIGHT, 2, 'red', "R"),
                 Wall(5, 110, 5, 0, 2, 'red', "L"), Wall(5, 255, 5, HEIGHT, 2, 'red', "L")]
        wall9 = []
        self.wall_indexes = [wall1, wall2, wall3, wall4, wall5, wall6, wall7, wall8, wall9]
        return self.wall_indexes

    def generate_NPCs(self):
        NPCs = [[], [], [], [], [], [], [NPC(helicopter, 1, 8, (130, 130), (350, 135))], [],
                [NPC(hostage1, 1, 6, (600, 270), (100, 100)), NPC(hostage2, 1, 4, (620, 195), (100, 100)),
                 NPC(hostage3, 1, 4, (690, 190), (100, 100)), NPC(hostage4, 1, 4, (730, 260), (100, 100)),
                 NPC(hostage5, 1, 4, (690, 295), (100, 100)), NPC(hostage6, 1, 4, (655, 250), (100, 100))]]
        return NPCs

    def generate_boss(self):
        boss_arr = [
            Boss(boss_forward_path, boss_reverse_path, boss_forward_attack_path, boss_reverse_attack_path, 1, 8,
                 [695, 108], 20, self.sprite)]
        return boss_arr

    def generate_boss_enemies(self):
        boss_enemies = [Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                              reverse_close_attack_img_path, 1, 4, [530, 10], 1),
                        Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                              reverse_close_attack_img_path, 1, 4, [680, 10], 1),
                        Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                              reverse_close_attack_img_path, 1, 4, [815, 20], 1),
                        Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                              reverse_close_attack_img_path, 1, 4, [815, 200], 1),
                        Enemy(enemy_shot_path, enemy_shot_path_r, forward_close_attack_img_path,
                              reverse_close_attack_img_path, 1, 4, [815, 400], 1)]
        return boss_enemies

    def whatFrame(self):
        if self.map.r == 1:
            if self.map.c == 1:
                return 1
            elif self.map.c == 2:
                return 2
            elif self.map.c == 3:
                return 3
        elif self.map.r == 2:
            if self.map.c == 1:
                return 4
            elif self.map.c == 2:
                return 5
            elif self.map.c == 3:
                return 6
        if self.map.r == 3:
            if self.map.c == 1:
                return 7
            elif self.map.c == 2:
                return 8
            elif self.map.c == 3:
                return 9

    def update(self):
        if len(self.NPCs[8]) == 0:
            self.saved = True
            if self.restarted is False:
                self.countdown.finish_timer()
            else:
                if self.whatFrame() == 7:
                    self.countdown.finish_timer()

        self.i += 1
        if self.keyboard.right:
            locked = False
            for w in self.wall_indexes[self.whatFrame() - 1]:
                if w.lockedRight() is False:
                    locked = True
            if locked is False:
                if self.i % 5 == 0:
                    self.sprite.next_frame()
                self.sprite.moveRight()
                self.sprite.reflect = False
                self.sprite.right = True

        if self.keyboard.left:
            locked = False
            for w in self.wall_indexes[self.whatFrame() - 1]:
                if w.lockedLeft() is False:
                    locked = True
            if locked is False:
                if self.i % 5 == 0:
                    self.sprite.prev_frame()
                self.sprite.moveLeft()
                self.sprite.reflect = True
                self.sprite.left = True

        if self.keyboard.up:
            locked = False
            for w in self.wall_indexes[self.whatFrame() - 1]:
                if w.lockedUp() is False:
                    locked = True
            if locked is False:
                if (self.keyboard.left is False) and (self.keyboard.right is False):
                    if self.i % 5 == 0:
                        self.sprite.next_frame()
                self.sprite.moveUp()
                self.sprite.up = True

        if self.keyboard.down:
            locked = False
            for w in self.wall_indexes[self.whatFrame() - 1]:
                if w.lockedDown() is False:
                    locked = True
            if locked is False:
                if (self.keyboard.left is False) and (self.keyboard.right is False):
                    if self.i % 5 == 0:
                        self.sprite.prev_frame()
                self.sprite.moveDown()
                self.sprite.down = True

        if self.keyboard.space:
            if self.keyboard.down is False and self.keyboard.up is False and self.keyboard.left is False and \
                    self.keyboard.right is False:
                if self.sprite.lookingRight:
                    if self.i % 6 == 0:
                        self.sprite.next_frame()
                else:
                    if self.i % 6 == 0:
                        self.sprite.prev_frame()
                self.sprite.spaceClicked = True

        if self.keyboard.down is False and self.keyboard.up is False and self.keyboard.left is False and \
                self.keyboard.right is False:
            if not self.sprite.animation_start:
                self.sprite.columns = 7
                if self.sprite.lookingRight:
                    if self.i % 8 == 0:
                        self.sprite.next_frame()
                else:
                    if self.i % 8 == 0:
                        self.sprite.prev_frame()
        else:
            self.been_hit = False

        if self.whatFrame() == 3:
            if self.i % 20 == 0:
                if len(self.boss_enemies) != 0:
                    self.enemy_indexes[2].append(self.boss_enemies[0])
                    self.boss_enemies.remove(self.boss_enemies[0])
                else:
                    if len(self.enemy_indexes[2]) == 0:
                        if len(self.boss) != 0:
                            self.boss_arr.append(self.boss[0])
                            self.boss.remove(self.boss[0])
                        else:
                            if len(self.boss_arr) == 0:
                                self.boss_killed = True
                                self.countdown.finish_timer()
                            else:
                                if len(self.wall_indexes[2]) > 22:
                                    self.wall_indexes[2].remove(self.wall_indexes[2][len(self.wall_indexes[2]) - 1])
                                b_health = (WIDTH / 3) * ((19 - (self.boss_arr[0].health)) / 20)
                                health_bar = Wall(WIDTH / 3, 20, ((WIDTH / 3) * 2) - b_health, 20, 5, 'lime', "U")
                                self.wall_indexes[2].append(health_bar)

        if self.keyboard.z:
            self.map.z = True
        else:
            self.map.z = False

        if self.keyboard.s:
            self.sprite.sprint()
        else:
            self.sprite.walk()

        self.map.check_map(self.sprite)

        if self.whatFrame() == 3:
            for boss in self.boss_arr:
                if (boss.position[0] + 50 > sprite.position[0] > boss.position[0] - 50) and (
                        (boss.position[1] + 50 > sprite.position[1] > boss.position[1] - 50) and self.i % 100 == 0):
                    self.close_attack = True
                    self.sprite.health -= 2
                else:
                    self.close_attack = False
                if self.i % 10 == 0:
                    boss.next_frame()

            for boss in self.boss_arr:
                if sprite.lookingRight:
                    if (boss.position[0] - 60 <= self.sprite.position[0] <= boss.position[0]) and \
                            (boss.position[1] - 30 <= self.sprite.position[1] <= boss.position[1] + 50) and \
                            (self.keyboard.space is True) and (self.keyboard.down is False and self.keyboard.up is False and
                                                               self.keyboard.left is False and self.keyboard.right is False):
                        if self.been_hit is False:
                            boss.health -= 1
                            self.been_hit = True
                        if boss.health == 0:
                            self.boss_arr.remove(boss)
                else:
                    if (boss.position[0] <= self.sprite.position[0] <= boss.position[0] + 65) and \
                            (boss.position[1] - 30 <= self.sprite.position[1] <= boss.position[1] + 50) and \
                            (self.keyboard.space is True) and (self.keyboard.down is False and self.keyboard.up is False and
                                                               self.keyboard.left is False and self.keyboard.right is False):
                        if self.been_hit is False:
                            boss.health -= 1
                            self.been_hit = True
                        if boss.health == 0:
                            self.boss_arr.remove(boss)

        if len(self.boss_arr) != 0:
            if self.boss_arr[0].health <= 0:
                self.boss_arr.remove(self.boss_arr[0])
        if self.sprite.health <= 0:
            self.countdown.finish_timer()

        for enemy in self.enemy_indexes[self.whatFrame() - 1]:
            if ((((sprite.position[0] > enemy.position[0]) and (sprite.position[0] <= enemy.position[0] + 50)) and
                 ((sprite.position[1] < enemy.position[1]) and (sprite.position[1] >= enemy.position[1] - 50))) or
                ((sprite.position[0] < enemy.position[0]) and (sprite.position[0] >= enemy.position[0] - 50)) and
                ((sprite.position[1] < enemy.position[1]) and (sprite.position[1] >= enemy.position[1] - 50))) \
                    and self.i % 100 == 0:
                self.close_attack = True
                self.sprite.health -= 1
            else:
                self.close_attack = False
            if self.i % 26 == 0:
                enemy.next_frame()
            for bullet in enemy.bullets:
                if (self.sprite.position[0] - ((self.sprite.frame_width / 2) - 50) <= bullet[0] <= self.sprite.position[
                    0] + ((self.sprite.frame_width / 2) - 50)) and (self.sprite.position[1] -
                                                                    ((self.sprite.frame_height / 2) - 50) <= bullet[
                                                                        1] <= self.sprite.position[1] +
                                                                    (self.sprite.frame_height / 2) + 10):
                    self.sprite.health -= 1
                    enemy.bullets.remove(bullet)
                if self.sprite.health <= 0:
                    self.countdown.time_left = 0

        if self.whatFrame() == 9:
            for NPCs in self.NPCs[8]:
                if NPCs.tied is False:
                    NPCs.position[0] += 1
                if (NPCs.position[0] - 20 <= self.sprite.position[0] <= NPCs.position[0] + 20) and \
                        (NPCs.position[1] - 20 <= self.sprite.position[1] <= NPCs.position[1] + 20):
                    count = 0
                    for enemy in self.enemy_indexes:
                        count += len(enemy)
                    if count == 0:
                        NPCs.tied = False

        for NPCs in self.NPCs[self.whatFrame() - 1]:
            if self.i % 7 == 0:
                NPCs.next_frame()
            if NPCs.position[0] >= WIDTH:
                self.NPCs[self.whatFrame() - 1].remove(NPCs)

        if len(self.NPCs[8]) == 0 and len(self.wall_indexes[5]) != 2:
            self.wall_indexes[5].remove(self.door)

        for enemy in self.enemy_indexes[self.whatFrame() - 1]:
            if self.whatFrame() == 3:
                for fireball in self.fireball.fireballs:
                    if (enemy.position[0] - 30 <= fireball[0][0] <= enemy.position[0] + 30) and \
                            (enemy.position[1] - 30 <= fireball[0][1] <= enemy.position[1] + 60):
                        enemy.health -= 1
                    if enemy.health == 0:
                        self.enemy_indexes[self.whatFrame() - 1].remove(enemy)

            if sprite.lookingRight:
                if (enemy.position[0] - 60 <= self.sprite.position[0] <= enemy.position[0]) and \
                        (enemy.position[1] - 30 <= self.sprite.position[1] <= enemy.position[1] + 50) and \
                        (self.keyboard.space is True) and (self.keyboard.down is False and self.keyboard.up is False and
                                                           self.keyboard.left is False and self.keyboard.right is False):
                    enemy.health -= 1
                    if enemy.health == 0:
                        self.enemy_indexes[self.whatFrame() - 1].remove(enemy)
            else:
                if (enemy.position[0] <= self.sprite.position[0] <= enemy.position[0] + 65) and \
                        (enemy.position[1] - 30 <= self.sprite.position[1] <= enemy.position[1] + 50) and \
                        (self.keyboard.space is True) and (self.keyboard.down is False and self.keyboard.up is False and
                                                           self.keyboard.left is False and self.keyboard.right is False):
                    enemy.health -= 1
                    if enemy.health == 0:
                        self.enemy_indexes[self.whatFrame() - 1].remove(enemy)

        for boss in self.boss_arr:
            if self.whatFrame() == 3:
                for fireball in self.fireball.fireballs:
                    if (boss.position[0] - 30 <= fireball[0][0] <= boss.position[0] + 30) and \
                            (boss.position[1] - 30 <= fireball[0][1] <= boss.position[1] + 60):
                        if self.been_hit is False:
                            boss.health -= 3
                            self.been_hit = True
                    if boss.health == 0:
                        self.boss_arr.remove(boss)
        if self.whatFrame() == 1:
            if self.keyboard.right:
                self.sr = 150
            if self.keyboard.left:
                self.sl = 150
            if self.keyboard.up:
                self.su = 150
            if self.keyboard.down:
                self.sd = 150

            if not self.keyboard.right:
                if self.sr > 0:
                    self.sr -= 1
                    locked = False
                    for w in self.wall_indexes[0]:
                        if w.lockedRight() is False:
                            locked = True
                    if not locked:
                        self.sprite.position[0] += 1
            if not self.keyboard.left:
                if self.sl > 0:
                    self.sl -= 1
                    locked = False
                    for w in self.wall_indexes[0]:
                        if w.lockedLeft() is False:
                            locked = True
                    if not locked:
                        self.sprite.position[0] -= 1
            if not self.keyboard.up:
                if self.su > 0:
                    self.su -= 1
                    locked = False
                    for w in self.wall_indexes[0]:
                        if w.lockedUp() is False:
                            locked = True
                    if not locked:
                        self.sprite.position[1] -= 1
            if not self.keyboard.down:
                if self.sd > 0:
                    self.sd -= 1
                    locked = False
                    for w in self.wall_indexes[0]:
                        if w.lockedDown() is False:
                            locked = True
                    if not locked:
                        self.sprite.position[1] += 1

        if self.sprite.shoot:
            self.fireball.shoot = True
            self.sprite.shoot = False

        if not self.keyboard.right:
            self.sprite.right = False
        if not self.keyboard.left:
            self.keyboard.left = False
        if not self.keyboard.up:
            self.sprite.up = False
        if not self.keyboard.down:
            self.keyboard.down = False

    def draw(self, canvas):
        if not self.countdown.is_finished():
            self.map.draw(canvas)
            self.sprite.draw(canvas)
            self.countdown.draw(canvas)
            self.fireball.draw(canvas)
            enemies = self.enemy_indexes[self.whatFrame() - 1]
            NPCs = self.NPCs[self.whatFrame() - 1]
            canvas.draw_text('Lives: ' + str(self.sprite.health), (25, 545), 32, 'Black', 'sans-serif')

            for n in NPCs:
                n.draw(canvas)
            for e in enemies:
                e.draw(canvas)
                if self.close_attack is False:
                    e.add_bullet(self.sprite.position)

            if self.whatFrame() == 3 and (len(self.boss_enemies) == 0 and len(enemies) == 0):
                for boss in self.boss_arr:
                    boss.draw(canvas)
                if len(self.wall_indexes[2]) > 22:
                    w = self.wall_indexes[2][len(self.wall_indexes[2]) - 1]
                    w.draw(canvas)

        else:
            if self.boss_killed is False:
                if self.saved is True and self.restarted is False:
                    canvas.draw_text("Well done soldier, you've saved all the hostages!", (WIDTH / 2 - 350, HEIGHT / 2),
                                     40, "Yellow", "sans-serif")
                    canvas.draw_text("With the time you have left, you must choose to either leave the building"
                                     " or attempt to defuse the bomb in the hangar", (WIDTH / 2 - 425, HEIGHT / 2 + 50),
                                     20, "Yellow", "sans-serif")
                    canvas.draw_text("Press SPACE to continue", (WIDTH / 2 - 140, HEIGHT / 2 + 150), 30, "Yellow",
                                     "sans-serif")
                    if self.keyboard.space:
                        self.countdown.set_time(self.countdown.end_time)
                        self.restarted = True
                else:
                    if self.saved is True:
                        if self.whatFrame() == 7:
                            canvas.draw_text("The airport might have blown up, but at least everyone is safe!",
                                             (WIDTH / 2 - 335, HEIGHT / 2 - 100), 30, "Yellow", "sans-serif")

                            output_text = "Your score " + str(self.score())
                            canvas.draw_text(output_text, (WIDTH / 2 - 75, HEIGHT / 2 + 200), 30, "Yellow",
                                             "sans-serif")
                    else:
                        canvas.draw_text("Game Over!", (WIDTH / 2 - 170, HEIGHT / 2), 80, "Red", "sans-serif")
                        canvas.draw_text("You've Failed!", (WIDTH / 2 - 85, HEIGHT / 2 + 100), 40, "Red", "sans-serif")

                        output_text = "Your score " + str(self.score())
                        canvas.draw_text(output_text, (WIDTH / 2 - 75, HEIGHT / 2 + 200), 30, "Red", "sans-serif")
            else:
                if self.sprite.health > 0:
                    canvas.draw_text("CONGRATULATIONS!", (WIDTH / 2 - 175, HEIGHT / 2), 40, "Green", "sans-serif")
                    canvas.draw_text(
                        "You've successfully defeated all enemies, saved all hostages, killed the Terrorist "
                        "Leader and also managed to survive!", (WIDTH / 2 - 425, HEIGHT / 2 + 50), 20, "Green",
                        "sans-serif")
                    canvas.draw_text("Excellent Work Agent! ", (WIDTH / 2 - 210, HEIGHT / 2 + 125), 50, "Green",
                                     "sans-serif")

                    output_text = "Your score " + str(self.score())
                    canvas.draw_text(output_text, (WIDTH / 2 - 75, HEIGHT / 2 + 200), 30, "Green", "sans-serif")
                else:
                    canvas.draw_text("Game Over!", (WIDTH / 2 - 170, HEIGHT / 2), 80, "Red", "sans-serif")
                    canvas.draw_text("You've Failed!", (WIDTH / 2 - 85, HEIGHT / 2 + 100), 40, "Red", "sans-serif")

                    output_text = "Your score " + str(self.score())
                    canvas.draw_text(output_text, (WIDTH / 2 - 75, HEIGHT / 2 + 200), 30, "Red", "sans-serif")
        self.update()

    def disable_mouse(self, position):
        return

    def get_position(self, position):
        if self.whatFrame() == 3:
            self.fireball.set_position(position, self.sprite.position)
            self.sprite.animation_start = True
            if self.sprite.lookingRight:
                self.sprite.c = 1
            else:
                self.sprite.c = self.sprite.columns

    def score(self):
        if self.sprite.health >= 0:
            score = self.sprite.health * 20
            score += self.countdown.end_time * 3
            if len(self.boss_arr) == 0 and len(self.boss) == 0:
                score += 350
        else:
            score = self.countdown.end_time * 3

        return score


def getSprite():
    sprite = Sprite(forwards_img_path, reverse_img_path, forward_attack_img_path, reverse_attack_img_path,
                    walk_img_path, reverse_walk_img_path, idle_sheet_path, idle_sheet_reverse_path, fireball_img_path,
                    fireball_reverse_img_path, 1, 8, 50)
    return sprite


kbd = Keyboard()
sprite = getSprite()
maps = Map(map_img_path, 3, 3)
boss_arr = [
    Boss(boss_forward_path, boss_reverse_path, boss_forward_attack_path, boss_reverse_attack_path, 1, 8, [695, 108],
         20, sprite)]
NPCs = [[], [], [], [], [], [], [NPC(helicopter, 1, 8, (130, 130), (350, 135))], [],
        [NPC(hostage1, 1, 6, (600, 270), (100, 100)), NPC(hostage2, 1, 4, (620, 195), (100, 100)),
         NPC(hostage3, 1, 4, (690, 190), (100, 100)), NPC(hostage4, 1, 4, (730, 260), (100, 100)),
         NPC(hostage5, 1, 4, (690, 295), (100, 100)), NPC(hostage6, 1, 4, (655, 250), (100, 100))]]

countdown = Countdown(Vector(WIDTH / 2, HEIGHT - 500), 300)
fireball = Fireball(charge_img_path, 1, 12)
