import math
import random


class Set_Power:
    def __init__(self):
        self.first_AP = []
        self.second_AP = []
        self.third_AP = []
        self.fourth_AP = []
        self.fifth_AP = []
        self.sixth_AP = []
        for i in range(0, 10 ** 4):
            term_of_AP = 2 + (i - 1) * 6
            self.first_AP.append(term_of_AP)
            term_of_AP = 1 + (i - 1) * 6
            self.second_AP.append(term_of_AP)
            term_of_AP = 0 + (i - 1) * 6
            self.third_AP.append(term_of_AP)
            term_of_AP = 3 + (i - 1) * 6
            self.fourth_AP.append(term_of_AP)
            term_of_AP = 4 + (i - 1) * 6
            self.fifth_AP.append(term_of_AP)
            term_of_AP = 5 + (i - 1) * 6
            self.sixth_AP.append(term_of_AP)


def move(self_obj, time_of_click, initial_velocity=0, has_hit_mystery_box=False):
    if not has_hit_mystery_box:
        floor_value = math.floor(time_of_click)

        if floor_value in self_obj.first_AP or floor_value in self_obj.fourth_AP:
            initial_velocity, deceleration = 15, 0.2
        if floor_value in self_obj.second_AP or floor_value in self_obj.fifth_AP:
            initial_velocity, deceleration = 11, 0.2
        if floor_value in self_obj.third_AP or floor_value in self_obj.sixth_AP:
            initial_velocity, deceleration = 8, 0.2
    else:
        list_of_choices = ["Very Fast", "Fast", "Slow", "Very Slow", "Stop"]
        choice = random.choice(list_of_choices)
        if choice == list_of_choices[0]:
            initial_velocity += 10
            deceleration = 0.2

        elif choice == list_of_choices[1]:
            initial_velocity += 7
            deceleration = 0.2

        elif choice == list_of_choices[2]:
            initial_velocity -= 3
            deceleration = 0.2

        elif choice == list_of_choices[3]:
            initial_velocity -= 5
            deceleration = 0.2

        else:
            initial_velocity -= initial_velocity
            deceleration = 0.2
    return initial_velocity, deceleration
