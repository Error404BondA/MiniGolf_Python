try:
    import pygame

    def thank_you():
        pygame.init()
        SCREEN = pygame.display.set_mode()
        pygame.display.toggle_fullscreen()
        SCREEN.fill((0, 170, 0))
        SMALLFONT = pygame.font.SysFont("Corbel", 70)
        THANK_YOU_MESSAGE = SMALLFONT.render("Thank you!", True, (255, 255, 255))
        done = False
        message_x = 960 - THANK_YOU_MESSAGE.get_width() // 2
        message_y = 540 - THANK_YOU_MESSAGE.get_height() // 2
        while not done:
            SCREEN.blit(THANK_YOU_MESSAGE, (message_x, message_y))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    done = True
            pygame.display.update()

        pygame.quit()


except:
    print("Done with the execution")
