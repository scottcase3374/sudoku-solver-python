from typing import List
from cell import Cell
from status import Status

class StrategyIntfc:
    def __init__(self):
        pass

    def process(self, full_src, coordinator):
        pass

class OnlyOneValidValStrategy(StrategyIntfc):
    def process(self, full_src : List[List[Cell]], coordinator):
        ret_val = False
        for  row in full_src:
            for col in row:
                if len(col.get_valid_vals()) == 1: # Only 1 possible value remaining
                    col.set_accepted_val(col.get_valid_vals().pop())
                    col.clear_valid_vals() # clear the valid values data once we used that value.
                    ret_val = True
        return ret_val

class SerialStrategy(StrategyIntfc):
    def process(self, full_src, coordinator):
        return self.process_private(full_src, coordinator, 0, -1) != Status.REJECT

    def process_private(self, full_src, coordinator, row, col):
        tmp_col = col
        col = tmp_col + 1
        col %= 9

        if col < tmp_col:
            row += 1

        if row == 9:
            return Status.ACCEPT

        cell = full_src[row][col]
        cur_cell_status = cell.get_status()

        if Status.ACCEPT == cur_cell_status:
            return self.process_private(full_src, coordinator, row, col)
        elif Status.UNKNOWN == cur_cell_status:
            for tmp_val in cell.get_valid_vals():
                cell.set_proposed_val(tmp_val)

                cur_group_status = coordinator.test(row, col)
                if Status.REJECT != cur_group_status:
                    cur_process_status = self.process_private(full_src, coordinator, row, col)

                    if Status.ACCEPT == cur_process_status:
                        return cur_process_status
        return cell.reject()
