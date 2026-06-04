import trees_first
import recolect_trees
import move_targets

time = 1



for i in range(time):
	coords_trees = trees_first.main()
	move_targets.main(coords_trees)
	#coords_trees = recolect_trees.main()
	
	#recolect_trees.move_origin()

	