// API route to proxy requests to the backend
import { NextRequest } from 'next/server';

export const dynamic = 'force-dynamic'; // Disable static generation for this route

export async function GET(request: NextRequest) {
  try {
    const backendUrl = process.env.BACKEND_URL || 'http://127.0.0.1:8000';

    // Get authorization header from the request
    const authHeader = request.headers.get('authorization');

    const url = new URL(request.url);
    const id = url.searchParams.get('id');

    let backendResponse;
    if (id) {
      backendResponse = await fetch(`${backendUrl}/todos/${id}`, {
        headers: authHeader ? { 'Authorization': authHeader } : {}
      });
    } else {
      backendResponse = await fetch(`${backendUrl}/todos`, {
        headers: authHeader ? { 'Authorization': authHeader } : {}
      });
    }

    const data = await backendResponse.json();

    return new Response(JSON.stringify(data), {
      status: backendResponse.status,
      headers: { 'Content-Type': 'application/json' },
    });
  } catch (error) {
    console.error('API route error:', error);
    return new Response(JSON.stringify({ error: 'Internal server error' }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' },
    });
  }
}

export async function POST(request: NextRequest) {
  try {
    const backendUrl = process.env.BACKEND_URL || 'http://127.0.0.1:8000';

    // Get authorization header from the request
    const authHeader = request.headers.get('authorization');

    const body = await request.json();

    const backendResponse = await fetch(`${backendUrl}/todos`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...(authHeader && { 'Authorization': authHeader })
      },
      body: JSON.stringify(body),
    });

    const data = await backendResponse.json();

    return new Response(JSON.stringify(data), {
      status: backendResponse.status,
      headers: { 'Content-Type': 'application/json' },
    });
  } catch (error) {
    console.error('API route error:', error);
    return new Response(JSON.stringify({ error: 'Internal server error' }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' },
    });
  }
}

export async function PUT(request: NextRequest) {
  return PATCH(request); // Handle PUT the same way as PATCH
}

export async function PATCH(request: NextRequest) {
  try {
    const backendUrl = process.env.BACKEND_URL || 'http://127.0.0.1:8000';

    // Get authorization header from the request
    const authHeader = request.headers.get('authorization');

    const url = new URL(request.url);
    const id = url.searchParams.get('id');
    const body = await request.json();

    const backendResponse = await fetch(`${backendUrl}/todos/${id}`, {
      method: 'PATCH',
      headers: {
        'Content-Type': 'application/json',
        ...(authHeader && { 'Authorization': authHeader })
      },
      body: JSON.stringify(body),
    });

    const data = await backendResponse.json();

    return new Response(JSON.stringify(data), {
      status: backendResponse.status,
      headers: { 'Content-Type': 'application/json' },
    });
  } catch (error) {
    console.error('API route error:', error);
    return new Response(JSON.stringify({ error: 'Internal server error' }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' },
    });
  }
}

export async function DELETE(request: NextRequest) {
  try {
    const backendUrl = process.env.BACKEND_URL || 'http://127.0.0.1:8000';

    // Get authorization header from the request
    const authHeader = request.headers.get('authorization');

    const url = new URL(request.url);
    const id = url.searchParams.get('id');

    const backendResponse = await fetch(`${backendUrl}/todos/${id}`, {
      method: 'DELETE',
      headers: {
        ...(authHeader && { 'Authorization': authHeader })
      }
    });

    const data = await backendResponse.json();

    return new Response(JSON.stringify(data), {
      status: backendResponse.status,
      headers: { 'Content-Type': 'application/json' },
    });
  } catch (error) {
    console.error('API route error:', error);
    return new Response(JSON.stringify({ error: 'Internal server error' }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' },
    });
  }
}