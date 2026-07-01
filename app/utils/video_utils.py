"""
LuxeFlow AI
Video Utilities
"""

from moviepy import VideoFileClip


def get_video_duration(video_path: str) -> str:
    """
    Returns the video duration formatted as MM:SS.
    """

    try:
        print(f"\nOpening: {video_path}")

        with VideoFileClip(video_path) as clip:

            print(f"Duration (seconds): {clip.duration}")

            total_seconds = int(clip.duration)

        minutes = total_seconds // 60
        seconds = total_seconds % 60

        duration = f"{minutes:02}:{seconds:02}"

        print(f"Formatted Duration: {duration}")

        return duration

    except Exception as e:

        print("\nERROR READING VIDEO:")
        print(e)

        return "--:--"