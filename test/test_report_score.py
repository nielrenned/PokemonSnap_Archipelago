from .bases import PokemonSnapTestBase
from ..report_score import achievable_report_score

class TestNormalReportScore(PokemonSnapTestBase):
    options = { 
        'report_score_total': 'true',
    }

    def test_max_report_score_achievable(self):
        all_state = self.multiworld.get_all_state()
        max_score = achievable_report_score(self.world, all_state)
        print(f'Max report score in logic: {max_score}')
        self.assertGreaterEqual(max_score, 220_000)

    def test_stored_report_score_is_current(self):
        state = self.multiworld.get_all_state()
        self.assertEqual(state.pokemon_snap_report_score(self.player), achievable_report_score(self.world, state))

class TestHardReportScore(PokemonSnapTestBase):
    options = { 
        'report_score_total': 'true',
        'hard_logic': 'true'
    }

    def test_max_report_score_achievable(self):
        all_state = self.multiworld.get_all_state()
        max_score = achievable_report_score(self.world, all_state)
        print(f'Max report score in logic: {max_score}')
        self.assertGreaterEqual(max_score, 250_000)