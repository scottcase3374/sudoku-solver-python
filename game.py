from coordinator import Coordinator
from cell import Cell
import time

class Game:
    def __init__(self):
        self.coordinator = Coordinator()
        self.data = []
        for r in range(0,9):
            rdata = []
            for c in range(0,9):
                rdata.append(Cell(self.coordinator))
            self.data.append(rdata)

        self.coordinator.init(self.data)
        self.curGameProcStartInstantDur = None

    def load(self, loader):
        loader.load(self.data, self.coordinator)
        return self

    def process(self, *args):
        milli_conv = 1000000
        startTime = time.perf_counter_ns()
        for arg in args:
            arg.process(self.data, self.coordinator)
        self.curGameProcStartInstantDur = (time.perf_counter_ns() - startTime) / milli_conv
        return self

    def display_board(self, include_remain_valid_vals):
        print(f"Total Time (solve): [milliseconds] {self.curGameProcStartInstantDur}")

        board_text = ""
        extra_output = ""
        board_with_extra = ""
        board_with_extra1 = ""

        for row in self.data:
            for col in row:
                tmp = f"{col.peek_proposal()[0]}  "
                board_text += tmp

                l, tmp_str = self.format_valid_val(col.get_valid_vals())

                buffer = f"{tmp:19s}"
                board_with_extra += buffer

                buffer = buffer = f"{tmp_str:19s}"
                board_with_extra1 += buffer
            board_text += "\n"
            extra_output += board_with_extra
            extra_output += "\n"
            extra_output += board_with_extra1
            extra_output += "\n"

            board_with_extra1 = ""
            board_with_extra = ""

        print(board_text + "\n\n")
        if include_remain_valid_vals:
            print( extra_output + "\n")

    def format_valid_val(self, valid_vals):
        strs = []
        for it in valid_vals:
            strs.append(str(it))

        vals_with_comma = ",".join(strs)
        val_str = "[*]" if len(valid_vals) == 9 else  f"[{vals_with_comma}]"
        return tuple((len(val_str), val_str))