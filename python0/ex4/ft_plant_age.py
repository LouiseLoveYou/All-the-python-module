# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plant_age.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/01 11:34:23 by kisella         #+#    #+#               #
#  Updated: 2026/12/09 11:11:51 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_plant_age():
    age = input("Enter plant age in days: ")
    age = int(age)
    if age <= 60:
        print("Plant needs more time to grow.")
    else:
        print("Plant is ready to harvest!")
