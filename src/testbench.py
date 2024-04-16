import os
from main import main as g_main
from kyler_hierarchical import main as k_main

if __name__ == '__main__':

	try:
		totalSize = 0
		abspath = os.path.abspath('./tests/prompts')
		path = './tests/prompts'

		files = os.listdir(path)

		for filename in files:
			filepath = os.path.join(path, filename)
			print(f'Testing {filepath}')
			# g_main(filepath)
			k_main(filepath)

	except Exception as e:
		print(f"Error occured while loading file: {e}.")