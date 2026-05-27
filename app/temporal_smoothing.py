import cv2

class TemporalSmoothing:
    def smooth(self,previous_frame,current_frame):
        return cv2.addWeighted(previous_frame, 0.5, current_frame, 0.5, 0)
    