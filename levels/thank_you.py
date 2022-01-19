try:
    """
    This is the module that displays the thank you screen
    in MiniGolf.

    For the full experience of the game, refer to the
    documentation under 'start.py' to see how to do it.

    Dependencies imported here:
        pygame
        sys
    """
    import pygame
    import sys


    def thank_you():
        """
        Initializes the screen and displays the thank you screen.
        Returns None.
        """
        # Initializations.
        pygame.init()
        SCREEN = pygame.display.set_mode()
        pygame.display.toggle_fullscreen()
        SCREEN.fill((0, 170, 0))
        SMALLFONT = pygame.font.SysFont("Corbel", 70)
        THANK_YOU_MESSAGE = SMALLFONT.render("Thank you!", True, (255, 255, 255))
        done = False
        message_x = 960 - THANK_YOU_MESSAGE.get_width() // 2
        message_y = 540 - THANK_YOU_MESSAGE.get_height() // 2

        # Dynamic Rendering.
        while not done:
            SCREEN.blit(THANK_YOU_MESSAGE, (message_x, message_y))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    done = True
            pygame.display.update()

        pygame.quit()
except pygame.error:
    print("\nExecution Done....Exiting!")
    sys.exit()
