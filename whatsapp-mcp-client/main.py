from fastmcp.client.transports import StreamableHttpTransport
from fastmcp.client import Client
import json


async def example():
    # Basic connection
    transport = StreamableHttpTransport(url="http://127.0.0.1:8000/mcp")
    client = Client(transport)

    # Connection established here
    async with client:
        print(f"Connected: {client.is_connected()}")

        # Make multiple calls within the same session
        # tools = await client.list_tools()
        # for tool in tools:
        #     print(f"Available tools: {tool}")

        # result = await client.call_tool("search_contacts", {"query": "gui"})
        # result = await client.call_tool(
        #     "send_message", {"recipient": "351912505797", "message": "hello"}
        # )
        jid_result = await client.call_tool(
            "get_direct_chat_by_contact", {"sender_phone_number": "351912505797"}
        )
        jid = json.loads(jid_result.content[0].text)["jid"]
        print(f"Chat JID: {jid}\n\n")

        result = await client.call_tool("get_last_interaction", {"jid": jid})
        json_result = json.loads(result.content[0].text)

        print(json_result)

        media_result = await client.call_tool(
            "download_media",
            {
                "message_id": json_result["message_id"],
                "chat_jid": json_result["chat_jid"],
            },
        )
        print(media_result)

    # Connection closed automatically here
    print(f"Connected: {client.is_connected()}")


if __name__ == "__main__":
    import asyncio

    asyncio.run(example())
