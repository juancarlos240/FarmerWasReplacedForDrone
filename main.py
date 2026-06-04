import trees_first
import recolect_trees

time = 100

for i in range(time):
	trees_first.main()
	recolect_trees.main()
	recolect_trees.move_origin()
	