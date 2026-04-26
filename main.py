# This is a sample Python script.
import sys
import os

from game import Game
from loader import FileLoader
from strategy import OnlyOneValidValStrategy, SerialStrategy

if __name__ == '__main__':
    if len(sys.argv) == 2:
        path = sys.argv[1]
        dir_list = os.listdir(path)
        for filename in dir_list:
            if filename.startswith("."):
                continue
            Game().load(FileLoader(os.path.join(path, filename))).process(OnlyOneValidValStrategy(), SerialStrategy()).display_board(True)





