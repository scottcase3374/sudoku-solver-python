from status import Status


class BaseView:
    def __init__(self):
        pass

    def validate(self):
        pass

    def update_used_values(self, val):
        pass

class RowView(BaseView):
    def __init__(self, full_src, row):
        super().__init__()
        self.full_src = full_src
        self.row = row

    def validate(self):
        used_vals = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

        for col in range(0, 9):
            used_vals[self.full_src[self.row][col].peek_proposal()[0]] += 1

        ret_status = Status.UNKNOWN
        if len(list(filter(lambda x: x == 1, used_vals[1:]))) == 9:  # count @ idx 1-9 = 1
            ret_status = Status.ACCEPT
        elif max(used_vals[1:]) > 1:  # any idx 1-9 > 1
            ret_status = Status.REJECT

        print(f"row {self.row} status: {str(ret_status)} vals: {str(used_vals)}")
        return ret_status

    def update_used_values(self, val):
        for c in range(0, 9):
            self.full_src[self.row][c].remove_used_val(val)

class ColView(BaseView):
    def __init__(self, full_src, col):
        super().__init__()
        self.full_src = full_src
        self.col = col

    def validate(self):
        used_vals = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

        for row in range(0, 9):
            used_vals[self.full_src[row][self.col].peek_proposal()[0]] += 1

        ret_status = Status.UNKNOWN
        if len(list(filter(lambda x: x == 1, used_vals[1:]))) == 9:  # count @ idx 1-9 = 1
            ret_status = Status.ACCEPT
        elif max(used_vals[1:]) > 1:  # any idx 1-9 > 1
            ret_status = Status.REJECT

        return ret_status

    def update_used_values(self, val):
        for r in range(0, 9):
            self.full_src[r][self.col].remove_used_val(val)

class BlockView(BaseView):
    def __init__(self, full_src, block_row_start, block_col_start):
        super().__init__()
        #self.full_src = full_src
        #self.block_row_start = block_row_start
        #self.block_col_start = block_col_start
        self.cell_block = self.extract_cell_block(full_src, block_row_start, block_col_start)


    def validate(self):
        used_vals = [0,0,0,0,0,0,0,0,0,0]

        for  row in range(0,3):
            for col in range(0,3):
                used_vals[self.cell_block[row][col].peek_proposal()[0]] += 1

        ret_status = Status.UNKNOWN
        if len(list(filter(lambda x: x == 1, used_vals[1:]))) == 9: # count @ idx 1-9 = 1
            ret_status = Status.ACCEPT
        elif max(used_vals[1:]) > 1: # any idx 1-9 > 1
            ret_status = Status.REJECT

        return ret_status

    def update_used_values(self, val):
        for r in range(0, 3):
            for c in range(0,3):
                self.cell_block[r][c].remove_used_val(val)

    def extract_cell_block(self, full_src, block_row_start, block_col_start):
        vect = [self.extract_row_cells(full_src, block_row_start, block_col_start),
                self.extract_row_cells(full_src, block_row_start+1, block_col_start),
                self.extract_row_cells(full_src, block_row_start+2, block_col_start)
                ]
        return vect

    def extract_row_cells(self, full_src, row_start, col_start):
        block_width = 3
        cols = full_src[row_start]
        vect = cols[col_start:col_start+block_width]
        return vect