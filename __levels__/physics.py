try:
    """
    This is the physics module for MiniGolf.
    """
    import pygame

    def obstacle_create(*ob):
        """
        This is the function that returns the bounds of each obstacle.
        Returns a 2D List of all the bounds objects.
        """
        ob_bounds = []
        for i in ob:
            x = i.x
            y = i.y
            obU = pygame.Rect(x, y, i.w, 20 if (i.h > 20) else 5)
            obD = pygame.Rect(x, y + i.h, i.w, 20 if (i.h > 20) else 5)
            obL = pygame.Rect(x, y, 20 if (i.w > 20) else 5, i.h)
            obR = pygame.Rect(x + i.w, y, 20 if (i.w > 20) else 5, i.h)
            ob_bounds.append([obU, obD, obL, obR])
        return ob_bounds

    def obstacle_collide(ob, ball):
        """
        This is the function that checks for the collision of the ball,
        with each obstacle.
        Returns a boolean 2D List,
        True => has collided
        False => has not collided.
        """
        ob_boolean = []
        for i in range(len(ob)):
            ob_boolean.append([])
            for j in ob[i]:
                if j.colliderect(ball):
                    ob_boolean[i].append(True)
                else:
                    ob_boolean[i].append(False)

        return ob_boolean


except:
    print("Done with execution")
