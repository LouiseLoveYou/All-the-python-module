# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_water_reminder.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/01 11:53:47 by kisella         #+#    #+#               #
#  Updated: 2026/12/01 14:09:42 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_water_reminder():
    watering = input("Days since last watering:")
    watering = int(watering)
    if watering > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
