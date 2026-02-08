import { NextRequest } from 'next/server';

export async function POST(request: NextRequest) {
  try {
    const { message, user_token } = await request.json();

    // Get the backend URL from environment
    const backendUrl = process.env.BACKEND_URL || 'http://127.0.0.1:8000';

    // Forward the request to the agent backend
    const agentResponse = await fetch(`${backendUrl}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message: message,
        user_token: user_token
      }),
    });

    // Get the response from the agent
    const agentData = await agentResponse.json();

    // Return the agent's response
    return new Response(JSON.stringify(agentData), {
      status: agentResponse.status,
      headers: { 'Content-Type': 'application/json' },
    });
  } catch (error) {
    console.error('Chat API error:', error);

    return new Response(
      JSON.stringify({
        success: false,
        response: 'Sorry, I encountered an error processing your request.'
      }),
      {
        status: 500,
        headers: { 'Content-Type': 'application/json' },
      }
    );
  }
}