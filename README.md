# Reports Bot

A collection of **Telegram** and **Slack** bots that send notifications after test runs.  
With these bots, business stakeholders and the whole team can quickly see the results of automated tests.  

The project includes setup instructions for both **Telegram** and **Slack** integrations.

---

## 🚀 Features
- Send test result statistics to **Telegram** or **Slack**
- Easy integration into CI/CD pipelines (GitLab, GitHub Actions, etc.)
- Simple configuration and setup

---

## 🔔 Notification Telegram Bot

1. Register a new bot using [@BotFather](https://t.me/BotFather) in Telegram.  
2. Save the generated token.  
3. Open a chat with your bot.  
4. Run in terminal:
   ```bash
   curl "https://api.telegram.org/bot<TOKEN>/getUpdates"
5. Make sure an empty dictionary is returned.
6. Send any message to the bot.
7. Run the request again:
    ```bash
   curl "https://api.telegram.org/bot<TOKEN>/getUpdates"
8. You will see a response like this:
    ```bash
    {"ok":true,"result":[{"update_id":730414635,"message":{"message_id":3,"from":{"id":553053788,"is_bot":false,"first_name":"Alexey","last_name":"| AQA Tutor","username":"akoledachkin","language_code":"en","is_premium":true},"chat":{"id":553053788,"first_name":"Alexey","last_name":"| AQA Tutor","username":"akoledachkin","type":"private"},"date":1734738781,"text":"eqw"}}]}
9. You need the id under the chat key — this is the chat where the bot will send messages.
For groups: add the bot to the group and repeat steps 4–9.

# 🔔 Notification Slack Bot

1. Go to [Slack API Apps](https://api.slack.com/apps).  
2. Click **Create New App > From scratch**.  
3. Choose a name for your bot and click **Create App**.  
4. Navigate to **Incoming Webhooks** and enable it.  
5. Click **Add New Webhook to Workspace**.  
6. Copy the generated Webhook URL and paste it into your project configuration.  

---

## 🔗 Useful links

- [Telegram Bot API Documentation](https://core.telegram.org/bots/api)  
- [Slack Webhooks Documentation](https://api.slack.com/messaging/webhooks)

