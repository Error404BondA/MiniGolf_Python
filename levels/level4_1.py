import random
import sys
import math
import time
import pygame
from helper_modules.obstacle_create import obstacle_create, obstacle_collide
from helper_modules.power_setter import Set_Power
from helper_modules.power_setter import move
from levels.level4_2 import level4_2_play
from levels.level4_3 import level4_3_play
from levels.level4_4 import level4_4_play


class Level4_1:
    def __init__(
        self,
        ball_colour,
        ball_position,
        user_text,
        cursor,
        obj,
        strokes,
        heading_font,
    ):
        self.OBSTACLE_POS = [
            (640, 150, 290, 20),
            (940, 220, 20, 140),
            (640, 410, 290, 20),
            (940, 480, 20, 140),
            (640, 670, 290, 20),
            (940, 740, 20, 140),
            (640, 930, 290, 20),
        ]
        self.HEADING_FONT = heading_font
        self.plot_line = False
        self.plot_power_bar = False
        self.plot_mystery_box = True
        self.strokes = strokes
        self.ball_radius = 10
        self.ball_position = ball_position
        self.ball_colour = ball_colour
        self.hole_position1 = (1540, 360)
        self.hole_position2 = (1630, 540)
        self.hole_position3 = (1540, 720)
        self.hole_colour = (0, 0, 0)
        self.hole_radius = 20
        self.user_text = user_text
        self.cursor = cursor
        self.obj = obj
        self.case = 0

    def create_objects(self):
        self.obstacles = []
        for position in self.OBSTACLE_POS:
            obstacle = pygame.Rect(position[0], position[1], position[2], position[3])
            self.obstacles.append(obstacle)

        self.obstacle_bounds = obstacle_create(self.obstacles)
        self.left = pygame.Rect(30, 30, 10, 1030)
        self.lower = pygame.Rect(30, 1050, 1870, 10)
        self.upper = pygame.Rect(30, 30, 1860, 10)
        self.right = pygame.Rect(1890, 30, 10, 1020)

    def plot_screen(self, screen):
        screen.fill((0, 175, 0))
        for obstacle in self.obstacles:
            pygame.draw.rect(
                screen, (0, 0, 0), (obstacle.x, obstacle.y, obstacle.w, obstacle.h)
            )
        pygame.draw.rect(
            screen, (0, 0, 0), (self.left.x, self.left.y, self.left.w, self.left.h)
        )
        pygame.draw.rect(
            screen, (0, 0, 0), (self.right.x, self.right.y, self.right.w, self.right.h)
        )
        pygame.draw.rect(
            screen, (0, 0, 0), (self.upper.x, self.upper.y, self.upper.w, self.upper.h)
        )
        pygame.draw.rect(
            screen, (0, 0, 0), (self.lower.x, self.lower.y, self.lower.w, self.lower.h)
        )
        self.ball = pygame.draw.circle(
            screen,
            self.ball_colour,
            self.ball_position,
            self.ball_radius,
        )
        self.hole1 = pygame.draw.circle(
            screen, self.hole_colour, self.hole_position1, self.hole_radius
        )
        self.hole2 = pygame.draw.circle(
            screen, self.hole_colour, self.hole_position2, self.hole_radius
        )
        self.hole3 = pygame.draw.circle(
            screen, self.hole_colour, self.hole_position3, self.hole_radius
        )
        strokes_text = self.HEADING_FONT.render(
            "Strokes :  " + str(self.strokes), True, (255, 255, 255)
        )
        screen.blit(strokes_text, (880, 0))
        level_text = self.HEADING_FONT.render(
            "Level : Level 4.1", True, (255, 255, 255)
        )
        screen.blit(level_text, (30, 0))
        if self.plot_line:
            self.line = pygame.draw.line(
                screen,
                (255, 255, 255),
                self.ball_position,
                (self.line_endpoint_x, self.line_endpoint_y),
            )
        pygame.display.update()

    def set_direction(self, screen):
        self.plot_line = True
        self.line_endpoint_x = self.ball_position[0] + 150
        self.line_endpoint_y = self.ball_position[1]
        self.plot_screen(screen)
        velocity_of_motion = 2
        angle = velocity_of_motion / 150
        cosine_angle = math.cos(angle)
        sine_angle = math.sin(angle)
        while True:
            pygame.event.pump()
            key = pygame.key.get_pressed()
            if key[pygame.K_d]:
                velocity_of_motion = 2
                self.line_endpoint_x -= velocity_of_motion * sine_angle
                self.line_endpoint_y += velocity_of_motion * cosine_angle
                angle += velocity_of_motion / 150
                cosine_angle = math.cos(angle)
                sine_angle = math.sin(angle)
            elif not key[pygame.K_d]:

                if (
                    self.line_endpoint_x > self.ball_position[0]
                    and self.line_endpoint_y > self.ball_position[1]
                ):
                    self.tan_of_angle = (
                        self.line_endpoint_y - self.ball_position[1]
                    ) / (self.line_endpoint_x - self.ball_position[0])
                    self.case = 4

                elif (
                    self.line_endpoint_x < self.ball_position[0]
                    and self.line_endpoint_y > self.ball_position[1]
                ):
                    self.tan_of_angle = (
                        self.line_endpoint_y - self.ball_position[1]
                    ) / (self.ball_position[0] - self.line_endpoint_x)
                    self.case = 3

                elif (
                    self.line_endpoint_x < self.ball_position[0]
                    and self.line_endpoint_y < self.ball_position[1]
                ):
                    self.tan_of_angle = (
                        self.ball_position[1] - self.line_endpoint_y
                    ) / (self.ball_position[0] - self.line_endpoint_x)
                    self.case = 2

                elif (
                    self.line_endpoint_x > self.ball_position[0]
                    and self.line_endpoint_y < self.ball_position[1]
                ):
                    self.tan_of_angle = (
                        self.ball_position[1] - self.line_endpoint_y
                    ) / (self.line_endpoint_x - self.ball_position[0])
                    self.case = 1
                else:
                    self.tan_of_angle = 0
                    self.case = 0
            if key[pygame.K_a]:
                velocity_of_motion = -2
                self.line_endpoint_x -= velocity_of_motion * sine_angle
                self.line_endpoint_y += velocity_of_motion * cosine_angle
                angle += velocity_of_motion / 150
                cosine_angle = math.cos(angle)
                sine_angle = math.sin(angle)
            elif not key[pygame.K_a]:

                if (
                    self.line_endpoint_x > self.ball_position[0]
                    and self.line_endpoint_y > self.ball_position[1]
                ):
                    self.tan_of_angle = (
                        self.line_endpoint_y - self.ball_position[1]
                    ) / (self.line_endpoint_x - self.ball_position[0])
                    self.case = 4

                elif (
                    self.line_endpoint_x < self.ball_position[0]
                    and self.line_endpoint_y > self.ball_position[1]
                ):
                    self.tan_of_angle = (
                        self.line_endpoint_y - self.ball_position[1]
                    ) / (self.ball_position[0] - self.line_endpoint_x)
                    self.case = 3

                elif (
                    self.line_endpoint_x < self.ball_position[0]
                    and self.line_endpoint_y < self.ball_position[1]
                ):
                    self.tan_of_angle = (
                        self.ball_position[1] - self.line_endpoint_y
                    ) / (self.ball_position[0] - self.line_endpoint_x)
                    self.case = 2

                elif (
                    self.line_endpoint_x > self.ball_position[0]
                    and self.line_endpoint_y < self.ball_position[1]
                ):
                    self.tan_of_angle = (
                        self.ball_position[1] - self.line_endpoint_y
                    ) / (self.line_endpoint_x - self.ball_position[0])
                    self.case = 1
                else:
                    self.tan_of_angle = 0
                    self.case = 0
            if key[pygame.K_SPACE]:
                self.plot_line = False
                return None
            if key[pygame.K_ESCAPE]:
                pygame.quit()
                sys.exit()
            self.plot_screen(screen)

    def set_power(self, screen):
        self.plot_power_bar = True
        time_of_first_press = time.time()
        self.y_of_upper_line = 1040
        while True:
            if self.y_of_upper_line == 1040:
                pygame.draw.rect(screen, (0, 0, 0), [5, 840, 20, 200])
                self.velocity_of_power_bar = -0.5
                self.case_for_power_bar = 1
                pygame.display.update()
            if self.y_of_upper_line == 840:
                pygame.draw.rect(screen, (0, 0, 0), [5, 840, 20, 200])
                self.velocity_of_power_bar = 0.5
                self.case_for_power_bar = 2
                pygame.display.update()
            if self.case_for_power_bar == 1:
                pygame.draw.rect(
                    screen,
                    (255, 0, 0),
                    [5, self.y_of_upper_line, 20, 1040 - self.y_of_upper_line],
                )
                pygame.display.update()
            if self.case_for_power_bar == 2:
                pygame.draw.rect(screen, (0, 0, 0), [5, 840, 20, 200])
                pygame.draw.rect(
                    screen,
                    (255, 0, 0),
                    [
                        5,
                        self.y_of_upper_line,
                        20,
                        200 - (self.y_of_upper_line - 840),
                    ],
                )
                pygame.display.update()

            pygame.display.update()
            pygame.event.pump()
            key = pygame.key.get_pressed()
            if key[pygame.K_w]:
                self.plot_power_bar = False
                self.strokes += 1
                time_of_second_press = time.time()
                change_in_time = time_of_second_press - time_of_first_press
                self_obj = Set_Power()
                velocity_of_ball, deceleration_of_ball = move(self_obj, change_in_time)
                return velocity_of_ball, deceleration_of_ball
            if key[pygame.K_ESCAPE]:
                pygame.quit()
                sys.exit()
            self.y_of_upper_line += self.velocity_of_power_bar

    def hit(self, velocity_x, velocity_y, deceleration_x, deceleration_y):

        if self.case == 0:
            self.ball_position[0] += velocity_x - deceleration_x / 2
        if self.case == 1:
            self.ball_position[0] += velocity_x - deceleration_x / 2
            self.ball_position[1] -= velocity_y - deceleration_y / 2
        elif self.case == 2:
            self.ball_position[0] -= velocity_x - deceleration_x / 2
            self.ball_position[1] -= velocity_y - deceleration_y / 2
        elif self.case == 3:
            self.ball_position[0] -= velocity_x - deceleration_x / 2
            self.ball_position[1] += velocity_y - deceleration_y / 2
        else:
            self.ball_position[0] += velocity_x - deceleration_x / 2
            self.ball_position[1] += velocity_y - deceleration_y / 2

        return velocity_x, velocity_y, deceleration_x, deceleration_y

    def ball_move(self, screen, initial_velocity, deceleration):
        sin_angle = (self.tan_of_angle) / (1 + (self.tan_of_angle) ** 2) ** (1 / 2)
        cos_angle = (1) / (1 + (self.tan_of_angle) ** 2) ** (1 / 2)
        velocity_y = initial_velocity * sin_angle
        velocity_x = initial_velocity * cos_angle
        deceleration_x = deceleration * cos_angle
        deceleration_y = deceleration * sin_angle
        while initial_velocity > 0:
            boolean_list = obstacle_collide(self.obstacle_bounds, self.ball)
            (
                velocity_x,
                velocity_y,
                deceleration_x,
                deceleration_y,
                initial_velocity,
                deceleration,
            ) = self.ball_check_collide(
                velocity_x,
                velocity_y,
                deceleration_x,
                deceleration_y,
                boolean_list,
                initial_velocity,
                deceleration,
            )
            if velocity_x is None:
                pygame.quit()
                if self.random_choice == "hole4_2":
                    level4_2_play(self.obj, self.cursor, self.strokes, self.user_text)
                elif self.random_choice == "hole4_3":
                    level4_3_play(self.obj, self.cursor, self.strokes, self.user_text)
                else:
                    level4_4_play(self.obj, self.cursor, self.strokes, self.user_text)

            self.plot_screen(screen)

    def ball_check_collide(
        self,
        velocity_x,
        velocity_y,
        deceleration_x,
        deceleration_y,
        boolean_list,
        velocity_of_ball,
        deceleration,
    ):

        for boolean in boolean_list:
            if boolean[0] and len(boolean) > 1:
                velocity_y = -velocity_y
                deceleration_y = -deceleration_y
                velocity_x, velocity_y, deceleration_x, deceleration_y = self.hit(
                    velocity_x, velocity_y, deceleration_x, deceleration_y
                )
                velocity_y += deceleration_y
                velocity_x -= deceleration_x
            if boolean[1]:
                velocity_y = -velocity_y
                deceleration_y = -deceleration_y
                velocity_x, velocity_y, deceleration_x, deceleration_y = self.hit(
                    velocity_x, velocity_y, deceleration_x, deceleration_y
                )
                velocity_y += deceleration_y
                velocity_x -= deceleration_x
            if boolean[2]:
                velocity_x = -velocity_x
                deceleration_x = -deceleration_x
                velocity_x, velocity_y, deceleration_x, deceleration_y = self.hit(
                    velocity_x, velocity_y, deceleration_x, deceleration_y
                )
                velocity_x += deceleration_x
                velocity_y -= deceleration_y
            if boolean[3]:
                velocity_x = -velocity_x
                deceleration_x = -deceleration_x
                velocity_x, velocity_y, deceleration_x, deceleration_y = self.hit(
                    velocity_x, velocity_y, deceleration_x, deceleration_y
                )
                velocity_x += deceleration_x
                velocity_y -= deceleration_y
            if (
                self.ball.colliderect(self.hole1)
                or self.ball.colliderect(self.hole2)
                or self.ball.colliderect(self.hole3)
            ):
                self.random_choice = random.choice(["hole4_2", "hole4_3", "hole4_4"])
                sql_query = "update Data set Current_Strokes = {}, Hole = '{}' where Name = '{}'".format(
                    self.strokes, self.random_choice, self.user_text.strip()
                )
                self.cursor.execute(sql_query)
                self.obj.commit()
                return None, None, None, None, None, None
        if self.ball.colliderect(self.left):
            velocity_x = -velocity_x
            deceleration_x = -deceleration_x
            velocity_x, velocity_y, deceleration_x, deceleration_y = self.hit(
                velocity_x, velocity_y, deceleration_x, deceleration_y
            )

            velocity_x += deceleration_x
            velocity_y -= deceleration_y
        if self.ball.colliderect(self.right):
            velocity_x = -velocity_x
            deceleration_x = -deceleration_x
            velocity_x, velocity_y, deceleration_x, deceleration_y = self.hit(
                velocity_x, velocity_y, deceleration_x, deceleration_y
            )
            velocity_x += deceleration_x
            velocity_y -= deceleration_y

        if self.ball.colliderect(self.upper):
            velocity_y = -velocity_y
            deceleration_y = -deceleration_y
            velocity_x, velocity_y, deceleration_x, deceleration_y = self.hit(
                velocity_x, velocity_y, deceleration_x, deceleration_y
            )
            velocity_x += deceleration_x
            velocity_y += deceleration_y

        if self.ball.colliderect(self.lower):
            velocity_y = -velocity_y
            deceleration_y = -deceleration_y
            velocity_x, velocity_y, deceleration_x, deceleration_y = self.hit(
                velocity_x, velocity_y, deceleration_x, deceleration_y
            )
            velocity_x -= deceleration_x
            velocity_y += deceleration_y
        else:
            velocity_x, velocity_y, deceleration_x, deceleration_y = self.hit(
                velocity_x, velocity_y, deceleration_x, deceleration_y
            )
            velocity_x -= deceleration_x
            velocity_y -= deceleration_y

        velocity_of_ball -= deceleration
        return (
            velocity_x,
            velocity_y,
            deceleration_x,
            deceleration_y,
            velocity_of_ball,
            deceleration,
        )


def get_ball_properties(obj, cursor, user_text):
    sql_statement = "select R, G, B from Data where Name = '{}'".format(
        user_text.strip()
    )
    cursor.execute(sql_statement)
    returned_data = cursor.fetchall()[0]
    ball_position = [150, 540]
    return returned_data, ball_position


def level4_1_play(obj, cursor, Strokes, user_text):
    pygame.init()
    # constants
    SCREEN = pygame.display.set_mode()
    HEADING_FONT = pygame.font.SysFont("Corbel", 40)
    pygame.display.toggle_fullscreen()
    pygame.display.set_caption("MiniGolf")
    SCREEN.fill((0, 175, 0))
    ball_colour, ball_position = get_ball_properties(obj, cursor, user_text)
    level4_1_obj = Level4_1(
        ball_colour,
        ball_position,
        user_text,
        cursor,
        obj,
        Strokes,
        HEADING_FONT,
    )
    level4_1_obj.create_objects()
    done = False
    while not done:
        level4_1_obj.plot_screen(SCREEN)
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                level4_1_obj.set_direction(SCREEN)
                initial_velocity, deceleration = level4_1_obj.set_power(SCREEN)
                level4_1_obj.ball_move(SCREEN, initial_velocity, deceleration)
            if event.type == pygame.QUIT:
                done = True
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                done = True
        pygame.display.update()

    pygame.quit()
