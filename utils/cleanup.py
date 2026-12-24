"""Реестр тестовых данных, созданных шагами теста."""


class CleanupRegistry:
    def __init__(self):
        self.courier_payloads = []
        self.order_tracks = []

    def add_courier(self, payload):
        self.courier_payloads.append(payload)

    def add_order(self, track):
        if track is not None:
            self.order_tracks.append(track)
