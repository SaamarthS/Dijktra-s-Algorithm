'''
*****************************************************************************************
*
*        		=================================================
*           	e-Yantra School Robotics Competition (eYSRC 2021)
*        		=================================================
*
*  This script is to be used to implement Competition Task titled- 'Implementing Dijkstra's Algorithm using Recursion'.
*  
*  This software is made available on an "AS IS WHERE IS BASIS".
*  Licensee/end user indemnifies and will keep e-Yantra indemnified from
*  any and all claim(s) that emanate from the use of the Software or
*  breach of the terms of this agreement.
*  
*  e-Yantra - A MOE project under National Mission on Education using ICT (NMEICT)
*
*****************************************************************************************
'''

# Team ID:          
# 					[ 13 ]
# Author List:      
# 					[ Navya, Saamarth, Ruhi, Amogha  ]
# Filename:         dijkstra_algorithm.py
# Functions:        
#                   [ build_graph, dijkstra , draw_path , print , import ]
# Global variables: 
# 					[ graph , shortest_path , path ,new_path , start_coord , end_coord ,lastkey ]

####################### IMPORT MODULES #######################
## You are not allowed to make any changes in this section. ##
## You have to implement this assignment with the available ##
## modules for this task.								    ##
##############################################################
import turtle
import os, sys

try:
	eval_script = __import__('eval_script_dijkstra')

except ImportError:
	print('\n[ERROR] Eval Script is not present in the current directory.')
	print('Your current directory is: ', os.getcwd())
	sys.exit()
##############################################################


################# ADD UTILITY FUNCTIONS HERE #################
## You can define any utility functions for your code.      ##
## Please add proper comments to ensure that your code is   ##
## readable and easy to understand.                         ##
##############################################################

##############################################################

def build_graph(grid_array):


	"""
	Purpose: This function takes the values of the nodes which are not blocked and finds the neighbours of that node .
	        It takes the values of neighbours next to it and below it but not behind it as we want the path to keep moving forward.
	        these values are stored in the dictionary graph
	---
	This function should build the graph required by Dijkstra's Algorithm.

	NOTE: Before proceeding, make sure you have gon through the video provided in the documentation.
	
	Input Arguments:
	---
	`grid_array`	:  [ list of tuples ]
		This list contains cells (excluding random obstacles) in the form (col, row) where the range of values of 
		col and row are fixed from -300 to 200. You can refer below for better understanding-

		(Start Node)
		(-300, 200) - - - - (200,200)
		|			  				|
		|	_	_	(0,0)	_	_	|
		|							|
		|							|
		(-300,-300) - - - - (200,-300)
							(End Node)
	
	Returns:
	---
	`graph` 	:  [ dictionary ]
		A dictionary consisting of Key, Value pairs as listed below-
		{(-300, 200): [(-200, 200)], (-200, 200): [(-300, 200), (-200, 100)] ...... }
			Node		Neighbor		Node		Neighbor 1	 Neighbor 2

	Example call:
	---
	graph=build_graph(grid_array)
	
	"""
##############	ADD YOUR CODE HERE	##############
	graph = {}
	for i in range(0, len(grid_array)):

		graph[grid_array[i]] = []

		if (grid_array[i][0]+100, grid_array[i][1]) in grid_array:
			graph[grid_array[i]].append(tuple((grid_array[i][0]+100, grid_array[i][1])))# this line checks if the neighbour to the right of the node is available and appends it in the list of tuples graph

		if (grid_array[i][0], grid_array[i][1] - 100) in grid_array:
			graph[grid_array[i]].append(tuple((grid_array[i][0], grid_array[i][1] - 100)))# this line checks if the neighbour to the bottom of the node is available and appends it in the list of tuples graph

##################################################
	return graph


def dijkstra(graph, start, end,path=[]): #Remove the arguments in boilerplate code.
	"""
	Purpose: This function takes the values from graph variable and it maps all the possible paths and checks which is the shortest path.
	         Then shortest path is returned .
	---
	This function should return the shortest path using Dijkstra's Algorithm.
	
	Input Arguments:
	---
	`To be decided by teams`
		
	Returns:
	---
	`shortest_path` 	:  [ list of tuples]
		List of tuples present in the shortest path. For example:
		[(-300, 200), (-300, 100), (-300, 0), ..... ]

	Example call:
	---
	path = dijkstra(`To be decided by teams`)
	
	"""
	##############	ADD YOUR CODE HERE	##############
	shortest_path = path

	path = path + [start] #adds tuples

	if start == end:# base case
		return path

	for i in range (0,len(graph[(start)])):
		if graph[(start)] != []:
			if graph[(start)][i] not in path:
				new_path = dijkstra(graph, graph[(start)][i], end, path)# a new path is stored in the new_path
				if new_path:
					if len(new_path) > len(shortest_path):# comparing path and shortest_path
						shortest_path = new_path# assigns the shortest_path
	return shortest_path

##################################################


def draw_path(path):
	"""
	Purpose: This function takes the value of the shortest_path and maps it using turtle
	---
	This function should draw the shortest path as shown in documentation.
	
	Input Arguments:
	---
	`path`	:	[list of tuples]

	Returns:
	---
	None

	Example call:
	---
	draw_path(path)
	
	"""
	##############	ADD YOUR CODE HERE	##############

	turtle.penup()
	turtle.goto(-245,250)
	turtle.pendown()
	turtle.stamp()
	for i in range (1,len(path)):
		turtle.goto(path[i][0]+55, path[i][1]+50)# makes sure the lines are drawn through center of the nodes
		turtle.stamp()

##################################################


# NOTE:	YOU ARE NOT ALLOWED TO MAKE ANY CHANGE TO THIS FUNCTION
# 
# Function Name:    main
#        Inputs:    None
#       Outputs:    None
#       Purpose:    The function does the following:
#					1. Initialize the screen
#					2. Draw grid
#					3. Build Graph
#					4. Find shortest path using Dijkstra's Algorithm
#					5. Draw the shortest path


if __name__ == "__main__":
	
	eval_script.initialize_screen() # Calling the predefined functions of 'eval_script_dijkstra.pyc' to setup the turtle screen.
	
	grid_array = eval_script.draw_grid() # Calling the predefined functions of 'eval_script_dijkstra.pyc' to generate a grid with randomized obstacles.

	graph = build_graph(grid_array)

	start_coord = (-300, 200)
	end_coord = (200, -300)

	turtle.setworldcoordinates(-400, -400, 400, 400)
	new_path = []

	path = dijkstra(graph, start_coord, end_coord, path=[])

	lastkey = list(graph.keys())[-1]# gives the last key value in the graph dictionary

	if lastkey not in path:
		print("No path exists between the start and end points.")# checks if the last key in the graph dictionarty is present in the path returned
	else:

		turtle.pencolor("royal blue")
		turtle.pensize(5)
		draw_path(path)

	#NOTE: DO NOT EDIT THE FOLLOWING LINES OF CODE.
	eval_script.generate_result()
	turtle.mainloop()
