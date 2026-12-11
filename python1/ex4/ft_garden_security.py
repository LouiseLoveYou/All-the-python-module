# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_security.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/10 10:59:54 by kisella         #+#    #+#               #
#  Updated: 2026/12/11 12:43:34 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age
        self._initial_height = height
        if height < 0:
            print("Height error")
            self._height = 0
            print("Try again")
        if age < 0:
            print("Age error")
            self._age = 0
            print("try again")

    def set_height(self, height: float) -> None:
        if height < 0:
            print("Height update rejected !")
            print(f"{self._name}: invalid height, can't be negative")
        else:
            self._height = height
            print(f"Height changed: {height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print("Age update rejected !")
            print(f"{self._age}: invalid age, can't be negative")
        else:
            self._age = age
            print(f"Age changed: {age} days old")

    def get_height(self) -> None:
        print(self._height)

    def get_age(self) -> None:
        print(self._age)

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, {self._age} days")


p1 = Plant("Rose", 25, 13)
p2 = Plant("Purple Orchid", 24, 22)
p3 = Plant("Sunflower", 32, 9)
p4 = Plant("Cactus", 43, 36)
p5 = Plant("Fern", 31, 18)


def garden_security() -> None:
    list_plant = [p1, p2, p3, p4, p5]
    print("=== Garden security ===")
    for plant in list_plant:
        plant.set_height(9)
        plant.set_age(8)
        plant.show()


if __name__ == "__main__":
    garden_security()
