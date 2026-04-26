
class Loader:
    def __init__(self):
        pass

    def load(self, data, coordinator):
        pass

class FileLoader(Loader):
    def __init__(self, path):
        super().__init__()
        self.path = path

    def load(self, data, coordinator):
        print("Loading " + self.path)
        row = -1
        col = 0
        with open(self.path, "r") as file:
            for line in file:
                for tmpVal in line.split(" "):
                    col %= 9
                    ctmp = col
                    col += 1
                    if ctmp == 0:
                        row += 1
                    try:
                        c = tmpVal.strip()
                        if c == "x":
                            continue
                        val = int(c)
                        data[row][ctmp].set_accepted_val(val)
                        data[row][ctmp].clear_valid_vals()
                        coordinator.remove_used_val(val, row, ctmp)
                    except ValueError:
                        pass
        return True


