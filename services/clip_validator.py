# class ClipValidator:

#     MIN_DURATION = 15
#     MAX_DURATION = 60
#     MAX_OVERLAP_PERCENT = 0.50

#     def validate(self, clips):

#         valid_clips = []

#         for clip in clips:

#             start = clip.get("start")
#             end = clip.get("end")

#             if start is None or end is None:
#                 print("Rejected: missing start/end time")
#                 continue

#             duration = float(end) - float(start)

#             if duration < self.MIN_DURATION:
#                 print(
#                     f"Rejected: too short ({duration:.2f}s)"
#                 )
#                 continue

#             if duration > self.MAX_DURATION:
#                 print(
#                     f"Rejected: too long ({duration:.2f}s)"
#                 )
#                 continue

#             if self.has_heavy_overlap(
#                 clip,
#                 valid_clips
#             ):
#                 print(
#                     "Rejected: too much overlap "
#                     f"({start:.2f}s → {end:.2f}s)"
#                 )
#                 continue

#             valid_clips.append(clip)

#         return valid_clips

#     def has_heavy_overlap(
#         self,
#         new_clip,
#         existing_clips
#     ):

#         new_start = float(new_clip["start"])
#         new_end = float(new_clip["end"])
#         new_duration = new_end - new_start

#         for old_clip in existing_clips:

#             old_start = float(old_clip["start"])
#             old_end = float(old_clip["end"])

#             overlap_start = max(
#                 new_start,
#                 old_start
#             )

#             overlap_end = min(
#                 new_end,
#                 old_end
#             )

#             overlap = max(
#                 0,
#                 overlap_end - overlap_start
#             )

#             overlap_percent = overlap / new_duration

#             if overlap_percent > self.MAX_OVERLAP_PERCENT:
#                 return True

#         return False


# clip_validator = ClipValidator()

class ClipValidator:

    MIN_DURATION = 8
    MAX_DURATION = 90
    MAX_OVERLAP_PERCENT = 0.70

    def validate(self, clips):

        valid_clips = []

        print(f"Clips received from AI: {len(clips)}")

        for index, clip in enumerate(clips, start=1):

            start = clip.get("start")
            end = clip.get("end")

            print("-" * 60)
            print(f"Checking clip {index}")
            print("Start:", start)
            print("End  :", end)
            print("Title:", clip.get("title", ""))

            if start is None or end is None:
                print("REJECTED: missing start/end time")
                continue

            duration = float(end) - float(start)

            print(f"Duration: {duration:.2f} seconds")

            if duration < self.MIN_DURATION:
                print(
                    f"REJECTED: too short. "
                    f"Minimum is {self.MIN_DURATION}s"
                )
                continue

            if duration > self.MAX_DURATION:
                print(
                    f"REJECTED: too long. "
                    f"Maximum is {self.MAX_DURATION}s"
                )
                continue

            if self.has_heavy_overlap(
                clip,
                valid_clips
            ):
                print(
                    f"REJECTED: overlap exceeds "
                    f"{self.MAX_OVERLAP_PERCENT * 100:.0f}%"
                )
                continue

            print("ACCEPTED")

            valid_clips.append(clip)

        return valid_clips

    def has_heavy_overlap(
        self,
        new_clip,
        existing_clips
    ):

        new_start = float(new_clip["start"])
        new_end = float(new_clip["end"])
        new_duration = new_end - new_start

        for old_clip in existing_clips:

            old_start = float(old_clip["start"])
            old_end = float(old_clip["end"])

            overlap_start = max(
                new_start,
                old_start
            )

            overlap_end = min(
                new_end,
                old_end
            )

            overlap = max(
                0,
                overlap_end - overlap_start
            )

            overlap_percent = overlap / new_duration

            print(
                f"Overlap with existing clip: "
                f"{overlap_percent * 100:.2f}%"
            )

            if overlap_percent > self.MAX_OVERLAP_PERCENT:
                return True

        return False


clip_validator = ClipValidator()