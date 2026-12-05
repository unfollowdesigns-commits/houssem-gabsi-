# -*- coding: utf-8 -*-
AGENTS = [
 ("Responds to enquiries", "at any hour"),
 ("Follows up on unpaid invoices", "on a set schedule"),
 ("Screens every application", "before anyone opens it"),
 ("Confirms bookings", "as they are made"),
 ("Prepares first drafts", "in your voice"),
 ("Publishes on schedule", "every week"),
 ("Sends the weekly figures", "to the people who need them"),
 ("Files documents", "in the right place, every time"),
]
# illustrative day for the capacity animation: hours at which each process above acts
DAY_HOURS = [[1,6,11,15,22],[9],[8,13,19],[7,12,17,21],[10,16],[8],[7],[9,11,14,18,23]]
FLOW_TRIGGER = "A client submits your enquiry form"
FLOW_STEPS = ["Read and categorised", "Recorded in your system", "Reply drafted in your voice", "Added to the weekly report"]
FLOW_END = "Ready for your approval"
NUMBERS = []

# what the systems connect to: (icon, name, detail)
CONNECT_LABEL = "Connections"
CONNECT_HEAD = 'It works with the tools you already use.'

CONNECT_INTRO = "No new software to learn. I connect what you have, through Claude connectors (MCP) when they exist, or through the tool's own API when they don't."

CONNECTS = [
 ("eye", "Any Claude connector (MCP)", "Your AI assistant works from your real data, not from whatever someone pastes in."),
 ("folder_in", "Custom API connections", "A tool without a ready connector gets one built, so it can join the rest."),
 ("moon_mail", "Email and calendar", "Replies drafted and meetings booked, without the back and forth."),
 ("speech", "Slack", "Approvals and alerts show up where your team already talks."),
 ("cv_read", "Your industry's software", "Your CRM or recruiting system stays up to date, and nobody copies between screens."),
 ("form", "Shopify and Etsy", "Orders, stock and listings stay in step without retyping."),
 ("pen", "Substack, LinkedIn and Instagram", "Write once, publish everywhere it belongs."),
 ("bars", "Websites, spreadsheets and databases", "Pages and figures update from one source, so nothing is kept twice."),
 ("calendar_tick", "Bookings and payments", "Schedule, places and payment on one screen."),
 ("invoice", "Quotes, invoices and documents", "What went quiet gets followed up, and files land in the right folder."),
]

CONNECT_NOTE = 'Nothing gets replaced. Your tools stay where they are and start talking to each other.'

