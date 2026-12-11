# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plant_factory.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/09 14:10:24 by kisella         #+#    #+#               #
#  Updated: 2026/12/11 12:40:23 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.initial_height = height

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")

    def grow(self) -> None:
        self.height = self.height + 0.8

    def older(self) -> None:
        self.age += 1


p1 = Plant("Rose", 25, 13)
p2 = Plant("Purple Orchid", 24, 22)
p3 = Plant("Sunflower", 32, 9)
p4 = Plant("Cactus", 43, 36)
p5 = Plant("Fern", 31, 18)


def plant_factory() -> None:
    list_plant = [p1, p2, p3, p4, p5]
    print("=== Plant Factory Output ===")
    for plant in list_plant:
        print("Created: ", end="")
        plant.show()
    plant.grow()


if __name__ == "__main__":
    plant_factory()
