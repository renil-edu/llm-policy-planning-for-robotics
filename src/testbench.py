import os
from single_layer import main as single_layer_main
from hierarchical import main as hierarchical_main
from hierarchical_model_choice import main as hierarchical_choice_main

if __name__ == '__main__':

	try:
		totalSize = 0
		abspath = os.path.abspath('./tests/prompts')
		path = './tests/prompts'

		files = os.listdir(path)

		for filename in files:
			filepath = os.path.join(path, filename)
			print(f'Testing {filepath}')
			#single_layer_main(filepath)
			# hierarchical_main(filepath)
			hierarchical_choice_main(filepath)

	except Exception as e:
		print(f"Error occured while loading file: {e}.")