from status import Status


class Cell:
    def __init__(self, coordinator):
        self.coordinator = coordinator
        self.content = (0, Status.UNKNOWN)
        self.valid_vals = {1,2,3,4,5,6,7,8,9}

    def set_proposed_val(self, val):
        if Status.ACCEPT != self.content[1]:
            self.content = (val, Status.UNKNOWN)
        else:
            print("Attempt to override an ACCEPTED cell: " + str(self.content[0]))

    def set_accepted_val(self, val):
        self.content = (val, Status.ACCEPT)

    def peek_proposal(self):
        return self.content

    def get_status(self):
        return self.content[1]

    def reject(self):
        if self.get_status() != Status.ACCEPT:
            self.content = (0, Status.UNKNOWN)
        else:
            print("Attempt to reject an ACCEPTED cell: " + str(self.content[0]))
        return Status.REJECT

    def is_unset(self):
        return 0 == self.content[0]

    def remove_used_val(self, val):
        if val in self.valid_vals:
            self.valid_vals.remove(val)

    def get_valid_vals(self):
        return self.valid_vals

    def clear_valid_vals(self):
        self.valid_vals.clear()

