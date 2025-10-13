"""
Integration Tests - CLI + Calculator Working Together
"""
import subprocess
import sys
import pytest


class TestCLIIntegration:
    """Test the CLI application integrating with the calculator module."""

    def run_cli(self, *args):
        """Helper method to run the CLI command and capture its output."""
        # Construct the command to be executed
        cmd = [sys.executable, 'src/cli.py'] + list(args)
        
        # Run the command
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False  # Do not raise exception on non-zero exit codes
        )
        return result

    def test_cli_add_integration(self):
        """Test that the CLI can perform addition correctly."""
        result = self.run_cli('add', '5', '3')
        assert result.returncode == 0
        assert result.stdout.strip() == '8'

    def test_cli_subtract_integration(self):
        """Test that the CLI can perform subtraction correctly."""
        result = self.run_cli('subtract', '5', '3')
        assert result.returncode == 0
        assert result.stdout.strip() == '2'

    def test_cli_subtract_missing_operand_error(self):
        """Test that the CLI handles a missing operand for subtraction gracefully."""
        # Call subtract with only one operand; the CLI should exit with a non-zero code
        # and print an error message.
        result = self.run_cli('subtract', '5')
        
        assert result.returncode == 1
        assert "Error: The 'subtract' operation requires a second number." in result.stdout