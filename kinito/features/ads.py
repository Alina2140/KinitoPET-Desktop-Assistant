"""Rare surprise ad popups from gameAssets/ads/."""

import random
import threading

from content.ads_lines import pick_ad_surprise_line
from kinito.assets import ads_directory, list_image_files


class AdsMixin:
    """Occasionally show a small ad window with feigned surprise."""

    AD_POPUP_CHANCE = 1 / 1400
    AD_MIN_LONG_EDGE_PX = 340
    AD_COMMENT_CHANCE = 0.35

    def maybe_trigger_random_ad(self) -> bool:
        """Roll for a rare ad popup; schedule on the Tk main thread if it hits."""
        if not getattr(self, "_ads_enabled", True):
            return False
        if getattr(self, "_focus_mode", False):
            return False
        if self.paused or getattr(
            self, "_is_position_locked_by_user", lambda: self.is_dragging
        )():
            return False
        if self._camera_active or self._browser_active:
            return False
        ad_chance = self.AD_POPUP_CHANCE * getattr(
            self, "_activity_chance_mult", lambda _id: 1.0
        )("random_ad")
        if random.random() >= ad_chance:
            return False
        self.root.after(0, self._show_random_ad_popup)
        return True

    def toggle_ads(self):
        """Enable or disable random ad popups."""
        from content import dialogue as dlg

        self._ads_enabled = not getattr(self, "_ads_enabled", True)
        if hasattr(self, "_persist_settings"):
            self._persist_settings()
        lines = dlg.ADS_ON_LINES if self._ads_enabled else dlg.ADS_OFF_LINES
        self.speak(dlg.pick_line(lines), skip_ai=True)

    def _show_random_ad_popup(self):
        """Open a small ad image window and optionally comment with mock surprise."""
        if not self._running:
            return
        images = list_image_files(ads_directory)
        if not images:
            return
        image_path = random.choice(images)
        threading.Thread(
            target=self._present_ad_popup,
            args=(image_path,),
            daemon=True,
        ).start()

    def _present_ad_popup(self, image_path):
        """Show the ad; sometimes speak a surprise line first."""
        if random.random() < self.AD_COMMENT_CHANCE:
            mood = self.get_mood() if hasattr(self, "get_mood") else None
            intensity = self.get_mood_intensity() if hasattr(self, "get_mood_intensity") else 0.0
            self.speak(pick_ad_surprise_line(mood, intensity))
            if not self._running:
                return
        self.root.after(
            0,
            lambda: self.show_popup_image(
                image_path,
                title="KinitoPET Ad",
                min_long_edge=self.AD_MIN_LONG_EDGE_PX,
                random_position=True,
            ),
        )
