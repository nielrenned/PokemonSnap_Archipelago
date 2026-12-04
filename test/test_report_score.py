from .bases import PokemonSnapTestBase
from ..constants import ACHIEVABLE_REPORT_SCORE
from ..report_score import achievable_report_score

class TestPoseSanity(PokemonSnapTestBase):
    options = { 
        'report_score_total': 'true',
    }

    def test_max_report_score_achievable(self):
        all_state = self.multiworld.get_all_state()
        max_score = achievable_report_score(self.world, all_state)
        print(f'Max report score in logic: {max_score}')
        self.assertGreaterEqual(max_score, 250_000)

    def test_stored_report_score_is_current(self):
        state = self.multiworld.get_all_state()
        self.assertEqual(state.count(ACHIEVABLE_REPORT_SCORE, self.player), achievable_report_score(self.world, state))