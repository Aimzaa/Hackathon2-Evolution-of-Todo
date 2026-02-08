// API route for registration
import { NextRequest } from 'next/server';

export async function POST(request: NextRequest) {
  try {
    const backendUrl = process.env.BACKEND_URL || 'http://127.0.0.1:8000';
    console.log('Register API: Attempting to connect to backend at:', backendUrl);

    const body = await request.json();
    const { email, password } = body;

    console.log('Register API: Received registration data:', { email });

    // Validate input data
    if (!email || !password) {
      console.error('Register API: Missing required fields', { email: !!email, password: !!password });
      return new Response(JSON.stringify({ error: 'Missing required fields' }), {
        status: 400,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    // Forward the request to the backend with timeout
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 15000); // 15 second timeout (increased)

    // Create form data manually to ensure proper encoding
    const formData = new URLSearchParams();
    formData.append('email', String(email || ''));
    formData.append('password', String(password || ''));

    console.log(`Register API: Form data to send:`, formData.toString());
    console.log(`Register API: Individual params - email: "${String(email || '')}", password: "****"`);

    let backendResponse;
    try {
      console.log(`Register API: Making fetch call to ${backendUrl}/auth/register`);

      backendResponse = await fetch(`${backendUrl}/auth/register`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: formData.toString(),
        signal: controller.signal,
      });

      console.log('Register API: Fetch call completed, status:', backendResponse.status);
    } catch (fetchError) {
      console.error('Register API: Fetch error:', fetchError);
      throw fetchError;
    } finally {
      clearTimeout(timeoutId);
    }

    console.log('Register API: Backend response status:', backendResponse.status);
    console.log('Register API: Backend response headers:', Object.fromEntries(backendResponse.headers.entries()));

    // Handle the response properly, checking if it's JSON or not
    let data;
    const contentType = backendResponse.headers.get('content-type');
    console.log('Register API: Response content type:', contentType);

    if (backendResponse.status >= 400) {
      // For error responses, get the error details
      const textData = await backendResponse.text();
      console.log('Register API: Error response text:', textData);

      try {
        data = JSON.parse(textData);
      } catch (parseError) {
        console.log('Register API: Failed to parse error response as JSON:', parseError);
        // If parsing fails, return the raw text or a generic error
        data = { detail: textData || `Backend error: ${backendResponse.status}`, error: `HTTP ${backendResponse.status}` };
      }

      return new Response(JSON.stringify(data), {
        status: backendResponse.status,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    if (contentType && contentType.includes('application/json')) {
      data = await backendResponse.json();
      console.log('Register API: Successfully parsed JSON response:', typeof data);
    } else {
      // If it's not JSON, convert text response to appropriate format
      const textData = await backendResponse.text();
      console.log('Register API: Raw non-JSON response text:', textData);
      try {
        data = JSON.parse(textData);
      } catch (parseError) {
        console.log('Register API: Failed to parse response as JSON:', parseError);
        // If parsing fails, return the raw text or a generic error
        data = { detail: textData || 'Unknown error occurred' };
      }
    }

    return new Response(JSON.stringify(data), {
      status: backendResponse.status,
      headers: { 'Content-Type': 'application/json' },
    });
  } catch (error) {
    console.error('Register API: Top-level error:', error);
    console.error('Register API: Error name:', error?.name);
    console.error('Register API: Error message:', error?.message);

    // Check if it's a timeout or network error
    if (error?.name === 'AbortError') {
      console.error('Register API: Request timed out');
      return new Response(JSON.stringify({ error: 'Request timeout', details: 'Could not connect to backend service - request timed out' }), {
        status: 504, // Gateway Timeout
        headers: { 'Content-Type': 'application/json' },
      });
    } else if (error?.name === 'TypeError' && error?.message?.includes('fetch')) {
      console.error('Register API: Network error during fetch');
      return new Response(JSON.stringify({ error: 'Network error', details: 'Could not reach backend service' }), {
        status: 502, // Bad Gateway
        headers: { 'Content-Type': 'application/json' },
      });
    } else if (error?.message?.includes('ECONNREFUSED') || error?.message?.includes('fetch failed')) {
      console.error('Register API: Connection refused or fetch failed');
      return new Response(JSON.stringify({ error: 'Connection error', details: 'Could not connect to backend service' }), {
        status: 502, // Bad Gateway
        headers: { 'Content-Type': 'application/json' },
      });
    }

    console.error('Register API: Unknown error, returning 500');
    return new Response(JSON.stringify({
      error: 'Internal server error',
      details: error instanceof Error ? error.message : String(error),
      stack: error instanceof Error ? error.stack : undefined
    }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' },
    });
  }
}