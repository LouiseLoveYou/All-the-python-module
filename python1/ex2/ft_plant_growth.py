# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plant_growth.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/09 13:17:17 by kisella         #+#    #+#               #
#  Updated: 2026/12/10 15:03:10 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.initial_height = height

    def show(self) -> None:
        print(f"{self.name}: {(self.height, 1)}cm, {self.age} days old")

    def grow(self) -> None:
        self.height = self.height + 0.8

    def older(self) -> None:
        self.age += 1


if __name__ == "__main__":
    rose = Plant("Rose", 25.0, 30)
    print("Garden Plant Growth")
    rose.show()

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.older()
        rose.grow()
        rose.show()

    weekly_growth = rose.height - rose.initial_height
    print(f"Growth this week: {weekly_growth}cm")
