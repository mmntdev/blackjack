#!/usr/bin/env python3
"""
ブラックジャックゲーム (Blackjack Game)
"""

import random
from enum import Enum
from typing import List


class Suit(Enum):
    """カードのスート"""
    HEARTS = "♥"
    DIAMONDS = "♦"
    CLUBS = "♣"
    SPADES = "♠"


class Card:
    """トランプのカード"""

    def __init__(self, suit: Suit, rank: str):
        self.suit = suit
        self.rank = rank

    def get_value(self) -> int:
        """カードの値を返す（Aは11として扱う）"""
        if self.rank in ['J', 'Q', 'K']:
            return 10
        elif self.rank == 'A':
            return 11
        else:
            return int(self.rank)

    def __str__(self) -> str:
        return f"{self.suit.value}{self.rank}"


class Deck:
    """トランプのデッキ"""

    def __init__(self):
        self.cards: List[Card] = []
        self.reset()

    def reset(self):
        """デッキをリセットして52枚のカードを作成"""
        self.cards = []
        ranks = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        for suit in Suit:
            for rank in ranks:
                self.cards.append(Card(suit, rank))
        self.shuffle()

    def shuffle(self):
        """デッキをシャッフル"""
        random.shuffle(self.cards)

    def deal(self) -> Card:
        """カードを1枚引く"""
        if len(self.cards) == 0:
            self.reset()
        return self.cards.pop()


class Hand:
    """プレイヤーまたはディーラーの手札"""

    def __init__(self):
        self.cards: List[Card] = []

    def add_card(self, card: Card):
        """手札にカードを追加"""
        self.cards.append(card)

    def get_value(self) -> int:
        """手札の合計値を計算（Aの処理含む）"""
        value = 0
        aces = 0

        for card in self.cards:
            value += card.get_value()
            if card.rank == 'A':
                aces += 1

        # Aを1として扱う必要がある場合の処理
        while value > 21 and aces > 0:
            value -= 10
            aces -= 1

        return value

    def is_blackjack(self) -> bool:
        """ブラックジャック（最初の2枚で21）かどうか"""
        return len(self.cards) == 2 and self.get_value() == 21

    def is_bust(self) -> bool:
        """バストしているか（21を超えているか）"""
        return self.get_value() > 21

    def clear(self):
        """手札をクリア"""
        self.cards = []

    def __str__(self) -> str:
        return " ".join(str(card) for card in self.cards)


class BlackjackGame:
    """ブラックジャックゲームのメインクラス"""

    def __init__(self):
        self.deck = Deck()
        self.player_hand = Hand()
        self.dealer_hand = Hand()

    def start_new_game(self):
        """新しいゲームを開始"""
        self.player_hand.clear()
        self.dealer_hand.clear()

        # プレイヤーとディーラーに2枚ずつ配る
        for _ in range(2):
            self.player_hand.add_card(self.deck.deal())
            self.dealer_hand.add_card(self.deck.deal())

    def show_initial_hands(self):
        """初期の手札を表示（ディーラーの1枚は伏せる）"""
        print("\n" + "=" * 50)
        print("ディーラーの手札:", self.dealer_hand.cards[0], "[?]")
        print("あなたの手札:", self.player_hand, f"(合計: {self.player_hand.get_value()})")
        print("=" * 50)

    def show_all_hands(self):
        """すべての手札を表示"""
        print("\n" + "=" * 50)
        print("ディーラーの手札:", self.dealer_hand, f"(合計: {self.dealer_hand.get_value()})")
        print("あなたの手札:", self.player_hand, f"(合計: {self.player_hand.get_value()})")
        print("=" * 50)

    def player_turn(self) -> bool:
        """プレイヤーのターン。バストしたらFalseを返す"""
        while True:
            if self.player_hand.is_bust():
                return False

            action = input("\nヒット(h) or スタンド(s)? ").lower().strip()

            if action == 'h':
                card = self.deck.deal()
                self.player_hand.add_card(card)
                print(f"\n引いたカード: {card}")
                print(f"あなたの手札: {self.player_hand} (合計: {self.player_hand.get_value()})")

                if self.player_hand.is_bust():
                    print("\nバスト！ 負けです。")
                    return False

            elif action == 's':
                return True

            else:
                print("無効な入力です。'h'（ヒット）または's'（スタンド）を入力してください。")

    def dealer_turn(self):
        """ディーラーのターン（17以上になるまで引く）"""
        print("\nディーラーのターン...")
        print(f"ディーラーの手札: {self.dealer_hand} (合計: {self.dealer_hand.get_value()})")

        while self.dealer_hand.get_value() < 17:
            card = self.deck.deal()
            self.dealer_hand.add_card(card)
            print(f"ディーラーが引いたカード: {card}")
            print(f"ディーラーの手札: {self.dealer_hand} (合計: {self.dealer_hand.get_value()})")

    def determine_winner(self) -> str:
        """勝者を判定"""
        player_value = self.player_hand.get_value()
        dealer_value = self.dealer_hand.get_value()

        # プレイヤーのブラックジャック
        if self.player_hand.is_blackjack() and not self.dealer_hand.is_blackjack():
            return "player_blackjack"

        # ディーラーのブラックジャック
        if self.dealer_hand.is_blackjack() and not self.player_hand.is_blackjack():
            return "dealer_blackjack"

        # 両方ブラックジャック
        if self.player_hand.is_blackjack() and self.dealer_hand.is_blackjack():
            return "push"

        # ディーラーのバスト
        if self.dealer_hand.is_bust():
            return "player"

        # 値の比較
        if player_value > dealer_value:
            return "player"
        elif player_value < dealer_value:
            return "dealer"
        else:
            return "push"

    def play_round(self):
        """1ラウンドをプレイ"""
        self.start_new_game()
        self.show_initial_hands()

        # ブラックジャックのチェック
        if self.player_hand.is_blackjack():
            print("\n🎉 ブラックジャック！")
            self.show_all_hands()
            winner = self.determine_winner()
            if winner == "player_blackjack":
                print("\n✨ あなたの勝ちです！（ブラックジャック）")
            else:
                print("\n引き分けです。")
            return

        # プレイヤーのターン
        if not self.player_turn():
            self.show_all_hands()
            return

        # ディーラーのターン
        self.dealer_turn()

        # 結果表示
        self.show_all_hands()
        winner = self.determine_winner()

        if winner == "player":
            print("\n✨ あなたの勝ちです！")
        elif winner == "dealer":
            print("\n💔 ディーラーの勝ちです。")
        elif winner == "dealer_blackjack":
            print("\n💔 ディーラーの勝ちです。（ブラックジャック）")
        else:
            print("\n🤝 引き分けです。")

    def play(self):
        """ゲームのメインループ"""
        print("=" * 50)
        print("ブラックジャックへようこそ！")
        print("=" * 50)

        while True:
            self.play_round()

            play_again = input("\nもう一度プレイしますか？ (y/n): ").lower().strip()
            if play_again != 'y':
                print("\nゲームを終了します。ありがとうございました！")
                break


if __name__ == "__main__":
    game = BlackjackGame()
    game.play()
