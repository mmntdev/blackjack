#!/usr/bin/env python3
"""
ブラックジャックゲームのテスト
"""

from blackjack import Card, Deck, Hand, BlackjackGame, Suit


def test_card_values():
    """カードの値のテスト"""
    print("Testing card values...")

    # 数字カード
    card = Card(Suit.HEARTS, '5')
    assert card.get_value() == 5, "Number card value incorrect"

    # 絵札
    card = Card(Suit.SPADES, 'K')
    assert card.get_value() == 10, "Face card value incorrect"

    # エース
    card = Card(Suit.DIAMONDS, 'A')
    assert card.get_value() == 11, "Ace value incorrect"

    print("✓ Card values test passed")


def test_deck():
    """デッキのテスト"""
    print("Testing deck...")

    deck = Deck()
    assert len(deck.cards) == 52, "Deck should have 52 cards"

    # カードを引く
    card = deck.deal()
    assert len(deck.cards) == 51, "Deck should have 51 cards after dealing one"

    print("✓ Deck test passed")


def test_hand_value():
    """手札の値計算のテスト"""
    print("Testing hand value calculation...")

    hand = Hand()
    hand.add_card(Card(Suit.HEARTS, '5'))
    hand.add_card(Card(Suit.DIAMONDS, '7'))
    assert hand.get_value() == 12, "Hand value should be 12"

    # エースの処理
    hand = Hand()
    hand.add_card(Card(Suit.HEARTS, 'A'))
    hand.add_card(Card(Suit.DIAMONDS, '9'))
    assert hand.get_value() == 20, "Hand with Ace should be 20"

    # エースが1として扱われるケース
    hand = Hand()
    hand.add_card(Card(Suit.HEARTS, 'A'))
    hand.add_card(Card(Suit.DIAMONDS, 'K'))
    hand.add_card(Card(Suit.CLUBS, '5'))
    assert hand.get_value() == 16, "Hand with Ace should be 16 (Ace as 1)"

    print("✓ Hand value test passed")


def test_blackjack():
    """ブラックジャックの判定テスト"""
    print("Testing blackjack detection...")

    hand = Hand()
    hand.add_card(Card(Suit.HEARTS, 'A'))
    hand.add_card(Card(Suit.DIAMONDS, 'K'))
    assert hand.is_blackjack(), "Should be blackjack"

    hand = Hand()
    hand.add_card(Card(Suit.HEARTS, '10'))
    hand.add_card(Card(Suit.DIAMONDS, '9'))
    hand.add_card(Card(Suit.CLUBS, '2'))
    assert not hand.is_blackjack(), "Should not be blackjack (3 cards)"

    print("✓ Blackjack detection test passed")


def test_bust():
    """バストの判定テスト"""
    print("Testing bust detection...")

    hand = Hand()
    hand.add_card(Card(Suit.HEARTS, 'K'))
    hand.add_card(Card(Suit.DIAMONDS, 'Q'))
    hand.add_card(Card(Suit.CLUBS, '5'))
    assert hand.is_bust(), "Should be bust (25)"

    hand = Hand()
    hand.add_card(Card(Suit.HEARTS, '10'))
    hand.add_card(Card(Suit.DIAMONDS, '9'))
    assert not hand.is_bust(), "Should not be bust (19)"

    print("✓ Bust detection test passed")


def test_game_initialization():
    """ゲーム初期化のテスト"""
    print("Testing game initialization...")

    game = BlackjackGame()
    game.start_new_game()

    assert len(game.player_hand.cards) == 2, "Player should have 2 cards"
    assert len(game.dealer_hand.cards) == 2, "Dealer should have 2 cards"

    print("✓ Game initialization test passed")


if __name__ == "__main__":
    print("=" * 50)
    print("Running Blackjack Game Tests")
    print("=" * 50)
    print()

    try:
        test_card_values()
        test_deck()
        test_hand_value()
        test_blackjack()
        test_bust()
        test_game_initialization()

        print()
        print("=" * 50)
        print("✓ All tests passed!")
        print("=" * 50)
    except AssertionError as e:
        print()
        print("=" * 50)
        print(f"✗ Test failed: {e}")
        print("=" * 50)
        exit(1)
