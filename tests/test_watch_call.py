"""scripts/android/watch_call.py: parse the incoming call Accept control and tap its centre."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("android_watch_call", ROOT / "scripts" / "android" / "watch_call.py")
watch_call = importlib.util.module_from_spec(spec)
spec.loader.exec_module(watch_call)

BANNER_XML = """<hierarchy rotation="0">
  <node class="android.view.ViewGroup" content-desc="" bounds="[0,0][1080,2400]">
    <node class="android.widget.TextView" text="Incoming video call" bounds="[60,180][700,260]" />
    <node class="android.widget.Button" clickable="true" content-desc="Decline call" bounds="[140,520][420,720]" />
    <node class="android.widget.Button" clickable="true" content-desc="Accept call" bounds="[660,520][940,720]" />
  </node>
</hierarchy>"""


class WatchCall(unittest.TestCase):
    def test_finds_accept_bounds_by_content_desc(self):
        self.assertEqual(watch_call.accept_bounds(BANNER_XML), [660, 520, 940, 720])

    def test_finds_accept_bounds_by_text(self):
        xml = BANNER_XML.replace('content-desc="Accept call"', 'text="Accept call"')
        self.assertEqual(watch_call.accept_bounds(xml), [660, 520, 940, 720])

    def test_ignores_missing_or_inverted_or_other_labels(self):
        self.assertIsNone(watch_call.accept_bounds("not xml"))
        self.assertIsNone(watch_call.accept_bounds("<hierarchy />"))
        self.assertIsNone(watch_call.accept_bounds(BANNER_XML.replace('content-desc="Accept call"', 'content-desc="Decline call"')))
        self.assertIsNone(watch_call.accept_bounds(BANNER_XML.replace("[660,520][940,720]", "[940,720][660,520]")))

    def test_centre_rounds_inward(self):
        self.assertEqual(watch_call.centre([660, 520, 940, 720]), (800, 620))
        self.assertEqual(watch_call.centre([1, 1, 2, 2]), (1, 1))

    def test_watch_taps_once_when_banner_appears(self):
        taps = []
        trees = ["<hierarchy />", BANNER_XML]
        result = watch_call.watch(2, 0.01, dump_fn=lambda: trees.pop(0) if len(trees) > 1 else BANNER_XML,
                                  tap_fn=lambda x, y: taps.append((x, y)))
        self.assertTrue(result["accepted"])
        self.assertEqual(taps, [(800, 620)])

    def test_watch_times_out_without_tapping(self):
        taps = []
        result = watch_call.watch(0.05, 0.01, dump_fn=lambda: "<hierarchy />", tap_fn=lambda x, y: taps.append((x, y)))
        self.assertFalse(result["accepted"])
        self.assertEqual(taps, [])


if __name__ == "__main__":
    unittest.main()
