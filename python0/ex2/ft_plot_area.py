# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plot_area.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/01 11:12:32 by kisella         #+#    #+#               #
#  Updated: 2026/12/09 10:59:09 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_plot_area():
    lenght = input("Enter length: ")
    lenght = int(lenght)
    width = input("Enter width: ")
    width = int(width)
    print("Plot area:", lenght * width)
