#!/usr/bin/env python3
"""
Kimi AI API Key Manager
Manages Kimi AI (Moonshot AI) API keys for Cursor integration
"""

import os
import sys
from colorama import Fore, Style, init
from config import get_config
from utils import get_user_documents_path

# Initialize colorama
init()

EMOJI = {
    "SUCCESS": "✅",
    "ERROR": "❌",
    "INFO": "ℹ️",
    "WARNING": "⚠️",
    "KEY": "🔑",
    "SETTINGS": "⚙️",
    "ROCKET": "🚀"
}


def configure_kimi_api(translator=None):
    """Configure Kimi AI API key settings"""
    try:
        config = get_config(translator)
        if not config:
            print(f"{Fore.RED}{EMOJI['ERROR']} Failed to load configuration{Style.RESET_ALL}")
            return False

        print(f"\n{Fore.CYAN}{'═' * 70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{EMOJI['ROCKET']} Kimi AI API Configuration{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'═' * 70}{Style.RESET_ALL}\n")

        # Display current configuration
        if config.has_section('AIKeys'):
            current_key = config.get('AIKeys', 'kimi_api_key', fallback='')
            current_endpoint = config.get('AIKeys', 'kimi_api_endpoint', fallback='https://api.moonshot.cn/v1')
            enabled = config.get('AIKeys', 'enable_kimi', fallback='false')
            
            masked_key = current_key[:8] + '...' + current_key[-4:] if len(current_key) > 12 else '(not set)'
            
            print(f"{Fore.YELLOW}{EMOJI['INFO']} Current Configuration:{Style.RESET_ALL}")
            print(f"  API Key: {masked_key}")
            print(f"  Endpoint: {current_endpoint}")
            print(f"  Status: {'Enabled' if enabled.lower() == 'true' else 'Disabled'}\n")

        # Menu options
        print(f"{Fore.GREEN}1.{Style.RESET_ALL} Set Kimi API Key")
        print(f"{Fore.GREEN}2.{Style.RESET_ALL} Set API Endpoint (Default: https://api.moonshot.cn/v1)")
        print(f"{Fore.GREEN}3.{Style.RESET_ALL} Enable/Disable Kimi API")
        print(f"{Fore.GREEN}4.{Style.RESET_ALL} Test API Connection")
        print(f"{Fore.GREEN}5.{Style.RESET_ALL} View Documentation")
        print(f"{Fore.GREEN}0.{Style.RESET_ALL} Return to Main Menu\n")

        choice = input(f"{Fore.CYAN}Select an option (0-5): {Style.RESET_ALL}").strip()

        if choice == '1':
            return set_kimi_api_key(config, translator)
        elif choice == '2':
            return set_kimi_endpoint(config, translator)
        elif choice == '3':
            return toggle_kimi_api(config, translator)
        elif choice == '4':
            return test_kimi_connection(config, translator)
        elif choice == '5':
            show_kimi_documentation()
            return True
        elif choice == '0':
            return True
        else:
            print(f"{Fore.RED}{EMOJI['ERROR']} Invalid option{Style.RESET_ALL}")
            return False

    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Error configuring Kimi API: {e}{Style.RESET_ALL}")
        return False


def set_kimi_api_key(config, translator=None):
    """Set Kimi AI API key"""
    try:
        print(f"\n{Fore.CYAN}{EMOJI['KEY']} Set Kimi API Key{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Get your API key from: https://platform.moonshot.cn/console/api-keys{Style.RESET_ALL}\n")
        
        api_key = input(f"{Fore.CYAN}Enter your Kimi API key (or 'cancel' to abort): {Style.RESET_ALL}").strip()
        
        if api_key.lower() == 'cancel':
            print(f"{Fore.YELLOW}{EMOJI['INFO']} Operation cancelled{Style.RESET_ALL}")
            return False
            
        if not api_key:
            print(f"{Fore.RED}{EMOJI['ERROR']} API key cannot be empty{Style.RESET_ALL}")
            return False
        
        # Validate API key format (basic check)
        if not api_key.startswith('sk-'):
            print(f"{Fore.YELLOW}{EMOJI['WARNING']} Warning: Kimi API keys typically start with 'sk-'{Style.RESET_ALL}")
            confirm = input(f"{Fore.CYAN}Continue anyway? (y/N): {Style.RESET_ALL}").strip().lower()
            if confirm != 'y':
                return False
        
        # Save to config
        if not config.has_section('AIKeys'):
            config.add_section('AIKeys')
        
        config.set('AIKeys', 'kimi_api_key', api_key)
        
        # Save config file
        config_dir = os.path.join(get_user_documents_path(), ".cursor-free-vip")
        config_file = os.path.join(config_dir, "config.ini")
        with open(config_file, 'w', encoding='utf-8') as f:
            config.write(f)
        
        print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Kimi API key saved successfully!{Style.RESET_ALL}")
        
        # Ask if user wants to enable it
        enable = input(f"\n{Fore.CYAN}Enable Kimi API now? (Y/n): {Style.RESET_ALL}").strip().lower()
        if enable != 'n':
            config.set('AIKeys', 'enable_kimi', 'true')
            with open(config_file, 'w', encoding='utf-8') as f:
                config.write(f)
            print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Kimi API enabled!{Style.RESET_ALL}")
        
        return True
        
    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Error setting API key: {e}{Style.RESET_ALL}")
        return False


def set_kimi_endpoint(config, translator=None):
    """Set Kimi API endpoint"""
    try:
        print(f"\n{Fore.CYAN}{EMOJI['SETTINGS']} Set Kimi API Endpoint{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Default endpoint: https://api.moonshot.cn/v1{Style.RESET_ALL}\n")
        
        endpoint = input(f"{Fore.CYAN}Enter API endpoint (or press Enter for default): {Style.RESET_ALL}").strip()
        
        if not endpoint:
            endpoint = 'https://api.moonshot.cn/v1'
        
        # Validate endpoint format
        if not endpoint.startswith('http'):
            print(f"{Fore.RED}{EMOJI['ERROR']} Invalid endpoint URL{Style.RESET_ALL}")
            return False
        
        # Save to config
        if not config.has_section('AIKeys'):
            config.add_section('AIKeys')
        
        config.set('AIKeys', 'kimi_api_endpoint', endpoint)
        
        # Save config file
        config_dir = os.path.join(get_user_documents_path(), ".cursor-free-vip")
        config_file = os.path.join(config_dir, "config.ini")
        with open(config_file, 'w', encoding='utf-8') as f:
            config.write(f)
        
        print(f"{Fore.GREEN}{EMOJI['SUCCESS']} API endpoint saved successfully!{Style.RESET_ALL}")
        return True
        
    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Error setting endpoint: {e}{Style.RESET_ALL}")
        return False


def toggle_kimi_api(config, translator=None):
    """Enable or disable Kimi API"""
    try:
        current_status = config.get('AIKeys', 'enable_kimi', fallback='false')
        new_status = 'false' if current_status.lower() == 'true' else 'true'
        
        config.set('AIKeys', 'enable_kimi', new_status)
        
        # Save config file
        config_dir = os.path.join(get_user_documents_path(), ".cursor-free-vip")
        config_file = os.path.join(config_dir, "config.ini")
        with open(config_file, 'w', encoding='utf-8') as f:
            config.write(f)
        
        status_text = 'enabled' if new_status == 'true' else 'disabled'
        print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Kimi API {status_text}!{Style.RESET_ALL}")
        return True
        
    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Error toggling API: {e}{Style.RESET_ALL}")
        return False


def test_kimi_connection(config, translator=None):
    """Test Kimi API connection"""
    try:
        print(f"\n{Fore.CYAN}{EMOJI['ROCKET']} Testing Kimi API Connection...{Style.RESET_ALL}\n")
        
        api_key = config.get('AIKeys', 'kimi_api_key', fallback='')
        endpoint = config.get('AIKeys', 'kimi_api_endpoint', fallback='https://api.moonshot.cn/v1')
        
        if not api_key:
            print(f"{Fore.RED}{EMOJI['ERROR']} No API key configured{Style.RESET_ALL}")
            return False
        
        try:
            import requests
            
            headers = {
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json'
            }
            
            # Test with a simple model list request
            response = requests.get(f'{endpoint}/models', headers=headers, timeout=10)
            
            if response.status_code == 200:
                print(f"{Fore.GREEN}{EMOJI['SUCCESS']} Connection successful!{Style.RESET_ALL}")
                print(f"{Fore.GREEN}{EMOJI['INFO']} API is working correctly{Style.RESET_ALL}")
                return True
            elif response.status_code == 401:
                print(f"{Fore.RED}{EMOJI['ERROR']} Authentication failed - Invalid API key{Style.RESET_ALL}")
                return False
            else:
                print(f"{Fore.RED}{EMOJI['ERROR']} Connection failed: HTTP {response.status_code}{Style.RESET_ALL}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"{Fore.RED}{EMOJI['ERROR']} Connection error: {e}{Style.RESET_ALL}")
            return False
        except ImportError:
            print(f"{Fore.YELLOW}{EMOJI['WARNING']} requests module not installed. Cannot test connection.{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}{EMOJI['INFO']} Install with: pip install requests{Style.RESET_ALL}")
            return False
            
    except Exception as e:
        print(f"{Fore.RED}{EMOJI['ERROR']} Error testing connection: {e}{Style.RESET_ALL}")
        return False


def show_kimi_documentation():
    """Show Kimi AI documentation"""
    print(f"\n{Fore.CYAN}{'═' * 70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{EMOJI['INFO']} Kimi AI API Documentation{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'═' * 70}{Style.RESET_ALL}\n")
    
    print(f"{Fore.YELLOW}About Kimi AI:{Style.RESET_ALL}")
    print("  Kimi AI is developed by Moonshot AI (月之暗面)")
    print("  It provides powerful language model capabilities\n")
    
    print(f"{Fore.YELLOW}Getting Started:{Style.RESET_ALL}")
    print("  1. Visit: https://platform.moonshot.cn")
    print("  2. Sign up for an account")
    print("  3. Navigate to API Keys section")
    print("  4. Generate a new API key")
    print("  5. Copy and paste it into this tool\n")
    
    print(f"{Fore.YELLOW}API Endpoint:{Style.RESET_ALL}")
    print("  Default: https://api.moonshot.cn/v1")
    print("  Compatible with OpenAI API format\n")
    
    print(f"{Fore.YELLOW}Supported Models:{Style.RESET_ALL}")
    print("  • moonshot-v1-8k")
    print("  • moonshot-v1-32k")
    print("  • moonshot-v1-128k\n")
    
    print(f"{Fore.YELLOW}Pricing:{Style.RESET_ALL}")
    print("  Visit https://platform.moonshot.cn/pricing for current rates\n")
    
    print(f"{Fore.CYAN}{'═' * 70}{Style.RESET_ALL}\n")
    input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")


def main(translator=None):
    """Main function for Kimi API manager"""
    while True:
        result = configure_kimi_api(translator)
        if not result:
            break
        
        # Ask if user wants to continue configuring
        continue_config = input(f"\n{Fore.CYAN}Continue configuring? (Y/n): {Style.RESET_ALL}").strip().lower()
        if continue_config == 'n':
            break


if __name__ == "__main__":
    main()
