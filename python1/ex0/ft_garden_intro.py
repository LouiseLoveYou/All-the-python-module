# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_intro.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/09 11:27:45 by kisella         #+#    #+#               #
#  Updated: 2026/12/09 12:26:35 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_garden_intro() -> None:
    name = "Rose"
    height = "25cm"
    age = "30 days"
    print("=== Welcome to My Garden ===")
    print("Plant:", name)
    print("Height:", height)
    print("Age:", age)
    print()
    print("=== End of the program ===")


if __name__ == "__main__":
    ft_garden_intro()
