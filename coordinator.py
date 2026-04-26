from status import Status
from view import BlockView, RowView, ColView

class Coordinator:
    def __init__(self):
        self.block_views = []
        self.row_views = []
        self.col_views = []

    def init(self, data):
        self.setup_block_views(data)
        self.setup_row_views(data)
        self.setup_col_views(data)

    def setup_block_views(self, data):
        for r in range(0,9,3):
            block = []
            for c in range(0,9,3):
                block.append(BlockView(data, r, c))
            self.block_views.append(block)

    def setup_row_views(self, data):
        for r in range(0,9):
            self.row_views.append(RowView(data, r))

    def setup_col_views(self, data):
        for c in range(0,9):
            self.col_views.append(ColView(data, c))

    def remove_used_val(self, val, row, col):
        self.col_views[col].update_used_values(val)
        self.row_views[row].update_used_values(val)
        self.row_col_to_block(row, col).update_used_values(val)

    def test(self, row, col):
        stats = [
            self.col_views[col].validate(),
            self.row_views[row].validate(),
            self.row_col_to_block(row, col).validate()]
        return self.filt_status(stats)

    def row_col_to_block(self, row, col):
        tmp_row = row // 3
        tmp_col = col // 3
        return self.block_views[tmp_row][tmp_col]

    def filt_status(self, stats):
        ret_status = Status.ACCEPT
        for stat in stats:
            if stat == Status.REJECT:
                ret_status = Status.REJECT
                break
            elif stat == Status.UNKNOWN:
                ret_status = Status.UNKNOWN

        return ret_status
