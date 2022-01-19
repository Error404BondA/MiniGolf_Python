try:
    """
    This is the Level1 module of MiniGolf.

    If you want the full experience of the game,
    try executing start.py located in 'MiniGolf',
    with:
        If you are using python3.x:
            $ python3 <absolute path to MiniGolf folder>/start.py
        If you are using python2.x:
            $ python <absolute path to MiniGolf folder>/start.py

    Or see the documentation under 'start.py' to get more information.

    Type in help(<Definition>) to get the full documentation of any definition.

    Remember :
    This module is assumed to be imported from
    'MiniGolf/' directory. So if you get any import errors,
    Please make sure that your current directory is 'MiniGolf' and then try
    importing this module.

    Dependencies imported here:
        sys
        math
        time
        pygame
        helper_modules.obstacle_create
        helper_modules.power_setter
        levels.level2
    """
# imports
    import sys
    import math
    import time
    import pygame
    from helper_modules.obstacle_create import obstacle_create, obstacle_collide
    from helper_modules.power_setter import Set_Power
    from helper_modules.power_setter import move
    from levels.level2 import level2_play


    class Level1:
        """
        Defines and manages all the core functionalities
        of Level1 of MiniGolf.
        """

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
            """
            Initialises the states of the variables.
            Returns None.

            ball_colour
                The colour property of the ball that needs to be used.
                Passed in as a tuple object with the respective RGB values.

            ball_position
                The position of the ball where it needs to be rendered.
                Passed in as a tuple object.

            user_text
                The name of the user entered in 'MiniGolf/start.py'
                Passed in as a string object.

            cursor
                The mysql.connector.Connect.cursor object
                to use the mysql database.

            obj
                The mysql.connector.Connect object passed
                after the connection is made in 'MiniGolf/start.py'.

            strokes
                The strokes passed in from the mysql database.
                Passed in as an integer.

            heading_font
                The universal font for the level.
                Should be passed in as a pygame.font.SysFont object
            """
            # Initializations
            self.OBSTACLE_POS = [
                (500, 390, 80, 300),
                (750, 100, 300, 80),
                (800, 750, 80, 300),
                (1200, 450, 300, 300),
            ]
            self.mystery_box_position = (1050, 250, 150, 150)
            self.mystery_box_colour = (150, 0, 150)
            self.plot_mystery_box = True
            self.HEADING_FONT = heading_font
            self.plot_line = False
            self.plot_power_bar = False
            self.strokes = strokes
            self.ball_radius = 10
            self.ball_position = ball_position
            self.ball_colour = ball_colour
            self.hole_position = (1770, 540)
            self.hole_colour = (0, 0, 0)
            self.hole_radius = 20
            self.user_text = user_text
            self.cursor = cursor
            self.obj = obj
            self.case = 0

        def create_objects(self):
            """
            Creates the obstacles as pygame.Rect objects and stores them.
            Returns None.
            """
            # Initializations
            self.obstacles = []
            self.left = pygame.Rect(30, 30, 10, 1030)
            self.lower = pygame.Rect(30, 1050, 1870, 10)
            self.upper = pygame.Rect(30, 30, 1860, 10)
            self.right = pygame.Rect(1890, 30, 10, 1020)

            # Dynamic Definitions.
            for position in self.OBSTACLE_POS:
                obstacle = pygame.Rect(position[0], position[1], position[2], position[3])
                self.obstacles.append(obstacle)

            self.obstacle_bounds = obstacle_create(self.obstacles)

        def plot_screen(self, screen):
            """
            Plots the objects defined in self.obstacles and
            adds more objects and data to self.
            Returns None.

            screen
                The pygame.Surface object on which the game renders the objects.
                The objects are defined in the class definition.
            """
            # Initializations and rendering
            screen.fill((0, 175, 0))
            if self.plot_mystery_box:
                self.mystery_box = pygame.draw.rect(
                    screen, self.mystery_box_colour, self.mystery_box_position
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
            self.hole = pygame.draw.circle(
                screen, self.hole_colour, self.hole_position, self.hole_radius
            )
            if self.plot_line:
                self.line = pygame.draw.line(
                    screen,
                    (255, 255, 255),
                    self.ball_position,
                    (self.line_endpoint_x, self.line_endpoint_y),
                )

            strokes_text = self.HEADING_FONT.render(
                "Strokes :  " + str(self.strokes), True, (255, 255, 255)
            )
            screen.blit(strokes_text, (880, 0))
            level_text = self.HEADING_FONT.render("Level : Level 1", True, (255, 255, 255))
            screen.blit(level_text, (30, 0))

            # Dynamic Rendering
            for obstacle in self.obstacles:
                pygame.draw.rect(
                    screen, (0, 0, 0), (obstacle.x, obstacle.y, obstacle.w, obstacle.h)
                )

            # Screen updation
            pygame.display.update()

        def set_direction(self, screen):
            """
            Handles the complete process of setting the direction of the shot.
            Returns None after completion.

            screen
                The pygame.Surface object on which the game renders the
                newly initialized objects.
            """
            # Initializations
            self.plot_line = True
            self.line_endpoint_x = self.ball_position[0] + 150
            self.line_endpoint_y = self.ball_position[1]
            velocity_of_motion = 2
            angle = velocity_of_motion / 150
            cosine_angle = math.cos(angle)
            sine_angle = math.sin(angle)

            # Dynamic Initializations and Programming Logic implementation
            self.plot_screen(screen)
            while True:
                pygame.event.pump()
                key = pygame.key.get_pressed()

                # Check cases
                if key[pygame.K_d]:
                    velocity_of_motion = 2
                    self.line_endpoint_x -= velocity_of_motion * sine_angle
                    self.line_endpoint_y += velocity_of_motion * cosine_angle
                    angle += velocity_of_motion / 150
                    cosine_angle = math.cos(angle)
                    sine_angle = math.sin(angle)
                elif not key[pygame.K_d]:

                    # Check specific cases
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

                    # Check specific cases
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

                # End Case check
                if key[pygame.K_SPACE]:
                    self.plot_line = False

                    # Return values
                    return None

                # Exit Sequence
                if key[pygame.K_ESCAPE]:
                    pygame.quit()
                    sys.exit()

                # Screen Refresh
                self.plot_screen(screen)

        def set_power(self, screen):
            """
            Plots and manages setting the power by the user.
            Returns the velocity and the deceleration of the ball.

            screen
                The pygame.Surface object on which the power bar is plotted.
            """
            # Initializations
            self.plot_power_bar = True
            time_of_first_press = time.time()
            self.y_of_upper_line = 1040

            # Programming Logic implementation and Dynamic Initializations
            while True:

                # Check cases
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

                # Screen Refresh
                pygame.display.update()

                # Key handler initializations
                pygame.event.pump()
                key = pygame.key.get_pressed()

                # Check cases for key handler
                if key[pygame.K_w]:
                    self.plot_power_bar = False
                    self.strokes += 1
                    time_of_second_press = time.time()
                    change_in_time = time_of_second_press - time_of_first_press
                    self_obj = Set_Power()
                    velocity_of_ball, deceleration_of_ball = move(self_obj, change_in_time)

                    # Return values
                    return velocity_of_ball, deceleration_of_ball

                # Escape Sequence
                if key[pygame.K_ESCAPE]:
                    pygame.quit()
                    sys.exit()
                self.y_of_upper_line += self.velocity_of_power_bar

        def hit(self, velocity_x, velocity_y, deceleration_x, deceleration_y):
            """
            Handles the cases defined in self.case
            to determine the direction of motion of the ball.
            Returns the updated values of the parameters passed.

            velocity_x
                x-component of the velocity of the ball
                Passed as a float object.

            velocity_y
                y-component of the velocity of the ball
                Passed as a float object.

            deceleration_x
                x-component of the deceleration of the ball
                Passed as a float object.

            deceleration_y
                y-component of the deceleration of the ball
                Passed as a float object.
            """
            # Check Cases
            if self.case == 0:
                self.ball_position[0] += velocity_x - deceleration_x / 2
            elif self.case == 1:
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

            # Return values
            return velocity_x, velocity_y, deceleration_x, deceleration_y

        def ball_move(self, screen, initial_velocity, deceleration):
            """
            Handles the mechanics of the motion of the ball.
            Returns None.

            screen
                The pygame.Surface object where the ball is plotted during motion.

            initial_velocity
                The initial resultant velocity of the ball
                Passed as a float object.

            deceleration
                The resultant deceleration of the ball
                Passed as a float object.
            """
            # Initializations
            self.sin_angle = (self.tan_of_angle) / (1 + (self.tan_of_angle) ** 2) ** (1 / 2)
            self.cos_angle = (1) / (1 + (self.tan_of_angle) ** 2) ** (1 / 2)
            velocity_y = initial_velocity * self.sin_angle
            velocity_x = initial_velocity * self.cos_angle
            deceleration_x = deceleration * self.cos_angle
            deceleration_y = deceleration * self.sin_angle

            # Dynamic Definitions and Programming Logic implementation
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

                # Check for the case when the level is over
                if velocity_x is None:
                    pygame.quit()
                    level2_play(self.obj, self.cursor, self.strokes, self.user_text)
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
            """
            Checks for the collision of the ball with the obstacles.
            Returns the updated values of the parameters passed.
            (Except for the parameter : boolean_list).

            velocity_x
                x-component of the velocity of the ball.
                Passed as a float object.

            velocity_y
                y-component of the velocity of the ball.
                Passed as a float object.

            deceleration_x
                x-component of the deceleration of the ball.
                Passed as a float object.

            deceleration_y
                y-component of the deceleration of the ball.
                Passed as a float object.

            boolean_list
                A list of boolean values containing the collision state of
                each of the obstacles with the ball.
                For the obstacles other than the borders, a check for
                the direction of collision is also done.

            velocity_of_ball
                The resultant velocity of the ball.
                Passed as a float object.

            deceleration
                The resultant deceleration of the ball.
                Passed as a float object.
            """
            # Dynamic Definitions and Programming Logic implementation
            for boolean in boolean_list:

                # Check cases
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

                # Specific Check case for collision with the hole
                if self.ball.colliderect(self.hole):
                    sql_query = "update Data set Current_Strokes = {}, Hole = 'hole2' where Name = '{}'".format(
                        self.strokes, self.user_text.strip()
                    )
                    self.cursor.execute(sql_query)
                    self.obj.commit()
                    return None, None, None, None, None, None

            if self.ball.colliderect(self.mystery_box):
                velocity_of_ball, deceleration = move(
                    self, 0, initial_velocity=velocity_of_ball, has_hit_mystery_box=True
                )
                velocity_x = velocity_of_ball * self.cos_angle
                velocity_y = velocity_of_ball * self.sin_angle
                deceleration_x = deceleration * self.cos_angle
                deceleration_y = deceleration * self.sin_angle
                self.plot_mystery_box = False
                self.mystery_box = pygame.Rect(1930, 1090, 20, 20)

            # Specific Check cases for collision with the borders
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

            # Return values
            return (
                velocity_x,
                velocity_y,
                deceleration_x,
                deceleration_y,
                velocity_of_ball,
                deceleration,
            )


    def get_ball_properties(obj, cursor, user_text):
        """
        Obtains the ball properties from the mysql database.
        Returns the colour of the ball and the position of the ball,
        as two different lists.

        obj
            The mysql.connector.connect object with a successful connection.

        cursor
            The mysql.connector.connect.cursor object for retrieval of data.

        user_text
            The username of the user entered during login.
            Passed as a string object.
        """
        # initializations
        sql_statement = "select R, G, B from Data where Name = '{}'".format(
            user_text.strip()
        )

        # Retrieval of the data
        cursor.execute(sql_statement)
        returned_data = cursor.fetchall()[0]
        ball_position = [150, 540]

        # Return values
        return returned_data, ball_position


    def level1_play(obj, cursor, Strokes, user_text):
        """
        The main function that can be called to execute this level.
        Returns None.

        obj
            The mysql.connector.connect object with a successful connection.

        cursor
            The mysql.connector.connect.cursor object
            for retrieval and updation of data.

        Strokes
            The number of strokes(or the previous score of the user)
            Here it is defaulted to 0.
            Passed as an integer object.

        user_text
            The username of the user entered during login.
            Passed as a string object.
        """
        # Initializations and constants
        pygame.init()
        SCREEN = pygame.display.set_mode()
        HEADING_FONT = pygame.font.SysFont("Corbel", 40)
        pygame.display.toggle_fullscreen()
        pygame.display.set_caption("MiniGolf")
        SCREEN.fill((0, 175, 0))
        ball_colour, ball_position = get_ball_properties(obj, cursor, user_text)
        level1_obj = Level1(
            ball_colour,
            ball_position,
            user_text,
            cursor,
            obj,
            Strokes,
            HEADING_FONT,
        )
        level1_obj.create_objects()
        done = False

        # Execution of the core functionalities
        while not done:
            level1_obj.plot_screen(SCREEN)
            for event in pygame.event.get():

                # Check cases
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    level1_obj.set_direction(SCREEN)
                    initial_velocity, deceleration = level1_obj.set_power(SCREEN)
                    level1_obj.ball_move(SCREEN, initial_velocity, deceleration)

                # Exit Sequences
                if event.type == pygame.QUIT:
                    done = True
                    obj.close()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    done = True
                    obj.close()
            # Display updation
            pygame.display.update()

        # Quitting pygame after the execution is over
        pygame.quit()
except pygame.error:
    print("\nExecution done...Exiting!")
    sys.exit()
