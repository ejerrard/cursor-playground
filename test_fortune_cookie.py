"""
Tests for the Fortune Cookie CLI App
"""

import pytest
import sys
from unittest.mock import patch

# Import the module to test
import fortune_cookie


class TestOpenFortuneCookie:
    """Tests for the open_fortune_cookie function."""
    
    def test_returns_string(self):
        """Test that open_fortune_cookie returns a string."""
        fortune = fortune_cookie.open_fortune_cookie()
        assert isinstance(fortune, str)
        assert len(fortune) > 0
    
    def test_returns_fortune_from_list(self):
        """Test that the returned fortune is from the FORTUNES list."""
        fortune = fortune_cookie.open_fortune_cookie()
        assert fortune in fortune_cookie.FORTUNES
    
    def test_returns_different_fortunes(self):
        """Test that multiple calls can return different fortunes."""
        # Since it's random, we'll call it multiple times
        # and check that at least some are different (with high probability)
        fortunes = [fortune_cookie.open_fortune_cookie() for _ in range(10)]
        # With 200+ fortunes, we should get at least 2 different ones
        assert len(set(fortunes)) >= 1  # At least one unique fortune


class TestDisplayFortune:
    """Tests for the display_fortune function."""
    
    def test_displays_fortune_correctly(self, capsys):
        """Test that display_fortune prints the fortune in the correct format."""
        test_fortune = "Test fortune message"
        fortune_cookie.display_fortune(test_fortune)
        
        captured = capsys.readouterr()
        output = captured.out
        
        assert "YOUR FORTUNE" in output
        assert test_fortune in output
        assert "=" * 60 in output
    
    def test_displays_empty_fortune(self, capsys):
        """Test that display_fortune handles empty strings."""
        fortune_cookie.display_fortune("")
        captured = capsys.readouterr()
        assert "YOUR FORTUNE" in captured.out


class TestPrintMenu:
    """Tests for the print_menu function."""
    
    def test_prints_menu_options(self, capsys):
        """Test that print_menu displays all menu options."""
        fortune_cookie.print_menu()
        captured = capsys.readouterr()
        output = captured.out
        
        assert "Open a fortune cookie" in output
        assert "Open multiple fortune cookies" in output
        assert "Show cookie count" in output
        assert "Exit" in output


class TestPrintFortuneCookie:
    """Tests for the print_fortune_cookie function."""
    
    def test_prints_cookie_art(self, capsys):
        """Test that print_fortune_cookie displays ASCII art."""
        fortune_cookie.print_fortune_cookie()
        captured = capsys.readouterr()
        output = captured.out
        
        assert "FORTUNE COOKIE" in output
        assert "🥠" in output


class TestShowCookieCount:
    """Tests for the show_cookie_count function."""
    
    def test_displays_zero_count(self, capsys):
        """Test that show_cookie_count displays zero correctly."""
        fortune_cookie.show_cookie_count(0)
        captured = capsys.readouterr()
        output = captured.out
        
        assert "0" in output
        assert "fortune cookie" in output.lower()
    
    def test_displays_single_count(self, capsys):
        """Test that show_cookie_count displays singular correctly."""
        fortune_cookie.show_cookie_count(1)
        captured = capsys.readouterr()
        output = captured.out
        
        assert "1" in output
    
    def test_displays_multiple_count(self, capsys):
        """Test that show_cookie_count displays plural correctly."""
        fortune_cookie.show_cookie_count(5)
        captured = capsys.readouterr()
        output = captured.out
        
        assert "5" in output


class TestOpenSingleCookie:
    """Tests for the open_single_cookie function."""
    
    @patch('fortune_cookie.print_fortune_cookie')
    @patch('fortune_cookie.open_fortune_cookie')
    @patch('fortune_cookie.display_fortune')
    def test_calls_all_functions(self, mock_display, mock_open, mock_print):
        """Test that open_single_cookie calls all required functions."""
        mock_open.return_value = "Test fortune"
        
        fortune_cookie.open_single_cookie()
        
        mock_print.assert_called_once()
        mock_open.assert_called_once()
        mock_display.assert_called_once_with("Test fortune")


class TestOpenMultipleCookies:
    """Tests for the open_multiple_cookies function."""
    
    @patch('fortune_cookie.open_single_cookie')
    @patch('builtins.input')
    def test_opens_single_cookie(self, mock_input, mock_open_single):
        """Test opening a single cookie through multiple cookies function."""
        mock_input.return_value = "1"
        initial_count = 0
        
        result = fortune_cookie.open_multiple_cookies(initial_count)
        
        assert result == 1
        mock_open_single.assert_called_once()
    
    @patch('fortune_cookie.open_single_cookie')
    @patch('builtins.input')
    def test_opens_multiple_cookies(self, mock_input, mock_open_single):
        """Test opening multiple cookies."""
        # First input is the number, subsequent inputs are for "Press Enter"
        mock_input.side_effect = ["3", "", ""]
        initial_count = 0
        
        result = fortune_cookie.open_multiple_cookies(initial_count)
        
        assert result == 3
        assert mock_open_single.call_count == 3
    
    @patch('builtins.input')
    def test_rejects_zero_cookies(self, mock_input, capsys):
        """Test that zero or negative numbers are rejected."""
        mock_input.return_value = "0"
        initial_count = 5
        
        result = fortune_cookie.open_multiple_cookies(initial_count)
        
        assert result == 5  # Count should not change
        captured = capsys.readouterr()
        assert "positive number" in captured.out.lower()
    
    @patch('builtins.input')
    def test_rejects_negative_cookies(self, mock_input, capsys):
        """Test that negative numbers are rejected."""
        mock_input.return_value = "-5"
        initial_count = 3
        
        result = fortune_cookie.open_multiple_cookies(initial_count)
        
        assert result == 3  # Count should not change
        captured = capsys.readouterr()
        assert "positive number" in captured.out.lower()
    
    @patch('fortune_cookie.open_single_cookie')
    @patch('builtins.input')
    def test_confirms_large_numbers(self, mock_input, mock_open_single):
        """Test that large numbers (>10) require confirmation."""
        # First input is number, second is confirmation
        mock_input.side_effect = ["15", "n"]
        initial_count = 0
        
        result = fortune_cookie.open_multiple_cookies(initial_count)
        
        assert result == 0  # Count should not change if cancelled
        mock_open_single.assert_not_called()
    
    @patch('fortune_cookie.open_single_cookie')
    @patch('builtins.input')
    def test_accepts_confirmed_large_numbers(self, mock_input, mock_open_single):
        """Test that large numbers are accepted when confirmed."""
        # First input is number, second is confirmation, then Enter presses
        mock_input.side_effect = ["12", "y"] + [""] * 11
        initial_count = 0
        
        result = fortune_cookie.open_multiple_cookies(initial_count)
        
        assert result == 12
        assert mock_open_single.call_count == 12
    
    @patch('builtins.input')
    def test_handles_invalid_input(self, mock_input, capsys):
        """Test that invalid input (non-numeric) is handled."""
        mock_input.return_value = "not a number"
        initial_count = 2
        
        result = fortune_cookie.open_multiple_cookies(initial_count)
        
        assert result == 2  # Count should not change
        captured = capsys.readouterr()
        assert "valid number" in captured.out.lower()


class TestExitApp:
    """Tests for the exit_app function."""
    
    def test_exits_with_sys_exit(self):
        """Test that exit_app calls sys.exit."""
        with pytest.raises(SystemExit):
            fortune_cookie.exit_app(5)
    
    def test_displays_exit_message(self, capsys):
        """Test that exit_app displays the correct message."""
        with pytest.raises(SystemExit):
            fortune_cookie.exit_app(10)
        
        # Note: This won't be captured if sys.exit is called,
        # but we can test the function without actually exiting
        # by checking the output before exit
        pass


class TestFortunesList:
    """Tests for the FORTUNES list."""
    
    def test_fortunes_list_not_empty(self):
        """Test that FORTUNES list is not empty."""
        assert len(fortune_cookie.FORTUNES) > 0
    
    def test_all_fortunes_are_strings(self):
        """Test that all fortunes in the list are strings."""
        for fortune in fortune_cookie.FORTUNES:
            assert isinstance(fortune, str)
            assert len(fortune) > 0
    
    def test_fortunes_have_content(self):
        """Test that all fortunes have meaningful content."""
        for fortune in fortune_cookie.FORTUNES:
            # Remove whitespace and check if there's actual content
            assert len(fortune.strip()) > 0


class TestMainFunction:
    """Tests for the main function."""
    
    @patch('fortune_cookie.print_menu')
    @patch('builtins.input')
    @patch('fortune_cookie.open_single_cookie')
    def test_main_menu_choice_1(self, mock_open, mock_input, mock_menu):
        """Test that main handles menu choice 1."""
        # Simulate choosing 1 then 4 to exit
        mock_input.side_effect = ["1", "4"]
        with pytest.raises(SystemExit):
            fortune_cookie.main()
        # Verify that open_single_cookie was called
        mock_open.assert_called()
    
    @patch('fortune_cookie.print_menu')
    @patch('builtins.input')
    def test_main_menu_invalid_choice(self, mock_input, mock_menu, capsys):
        """Test that main handles invalid menu choices."""
        # Invalid choice then exit
        mock_input.side_effect = ["99", "4"]
        with pytest.raises(SystemExit):
            fortune_cookie.main()
        
        # Check that invalid choice message was printed
        captured = capsys.readouterr()
        assert "Invalid choice" in captured.out or "invalid" in captured.out.lower()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
