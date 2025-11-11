# Kimi AI API Integration Guide

This guide explains how to set up and use Kimi AI (Moonshot AI) API with Cursor Free VIP.

## What is Kimi AI?

Kimi AI is a powerful language model developed by Moonshot AI (月之暗面). It offers:
- Extended context windows (up to 128k tokens)
- High-quality Chinese and English language understanding
- Competitive pricing compared to other AI models
- OpenAI-compatible API format

## Getting Started

### 1. Create a Kimi AI Account

1. Visit [Moonshot AI Platform](https://platform.moonshot.cn)
2. Sign up for a free account
3. Navigate to the API Keys section at: https://platform.moonshot.cn/console/api-keys
4. Generate a new API key

### 2. Configure Kimi API in Cursor Free VIP

Run the tool and select option `18` from the main menu:

```
18. 🚀 Kimi AI API Configuration
```

#### Configuration Options:

**Option 1: Set Kimi API Key**
- Enter your API key obtained from Moonshot AI
- The key will be securely stored in your configuration file
- Option to enable the API immediately after setting

**Option 2: Set API Endpoint**
- Default endpoint: `https://api.moonshot.cn/v1`
- Only change if you're using a proxy or custom endpoint

**Option 3: Enable/Disable Kimi API**
- Toggle the API on/off without removing your key
- Useful for temporary switching between AI providers

**Option 4: Test API Connection**
- Verifies your API key is valid
- Checks connectivity to Moonshot AI servers
- Requires `requests` library (`pip install requests`)

**Option 5: View Documentation**
- Shows detailed information about Kimi AI
- Pricing information
- Available models

## Available Models

Kimi AI supports the following models:

| Model | Context Window | Best For |
|-------|---------------|----------|
| moonshot-v1-8k | 8,000 tokens | Quick queries, code completion |
| moonshot-v1-32k | 32,000 tokens | Medium documents, conversations |
| moonshot-v1-128k | 128,000 tokens | Large codebases, long documents |

## Configuration File

Your Kimi AI settings are stored in:
- Windows: `C:\Users\[YourUsername]\Documents\.cursor-free-vip\config.ini`
- macOS/Linux: `~/Documents/.cursor-free-vip/config.ini`

### Configuration Structure:

```ini
[AIKeys]
kimi_api_key = sk-xxx...
kimi_api_endpoint = https://api.moonshot.cn/v1
enable_kimi = true
openai_api_key = 
anthropic_api_key = 
enable_openai = false
enable_anthropic = false
```

## Security Best Practices

1. **Never share your API key** - Keep it private
2. **Rotate keys regularly** - Generate new keys periodically
3. **Monitor usage** - Check your Moonshot AI dashboard for unexpected usage
4. **Use environment-specific keys** - Different keys for development and production

## Pricing

Visit [Moonshot AI Pricing](https://platform.moonshot.cn/pricing) for current rates.

As of the last update:
- Pay-as-you-go model
- Competitive rates per 1k tokens
- Free tier available for testing

## Troubleshooting

### Common Issues:

#### 1. "Invalid API key" error
- Verify your key is correct (should start with `sk-`)
- Check that the key hasn't expired
- Ensure you've copied the entire key without spaces

#### 2. "Connection error"
- Check your internet connection
- Verify firewall settings aren't blocking the API endpoint
- Try using a VPN if you're in a restricted region

#### 3. "requests module not installed"
```bash
pip install requests
```

#### 4. API key not being used by Cursor
- Ensure `enable_kimi = true` in config.ini
- Restart Cursor after configuration changes
- Check that no other AI API is taking precedence

## API Compatibility

Kimi AI uses an OpenAI-compatible API format, which means:
- Easy integration with existing OpenAI-based tools
- Similar request/response structure
- Can be used as a drop-in replacement for OpenAI in many cases

## Support

For issues specific to:
- **Cursor Free VIP**: Open an issue at [GitHub Issues](https://github.com/yeongpin/cursor-free-vip/issues)
- **Kimi AI API**: Contact Moonshot AI support or visit their documentation

## Additional Resources

- [Moonshot AI Platform](https://platform.moonshot.cn)
- [Moonshot AI Documentation](https://platform.moonshot.cn/docs)
- [API Reference](https://platform.moonshot.cn/docs/api-reference)

## Example Usage

Once configured, you can use Kimi AI directly in Cursor for:
- Code completion
- Code explanation
- Refactoring suggestions
- Documentation generation
- Bug fixing assistance

The AI will automatically use your Kimi API when enabled, providing intelligent coding assistance powered by Moonshot AI's language models.

---

**Note**: This is an educational tool. Please comply with Moonshot AI's terms of service when using their API.
