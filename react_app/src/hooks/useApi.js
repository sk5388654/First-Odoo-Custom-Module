/**
 * Custom hook for API calls
 * Provides loading, error, and data states
 */
import { useState, useCallback } from 'react'
import axios from 'axios'

export function useApi() {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const call = useCallback(async (method, url, data = null) => {
    try {
      setLoading(true)
      setError(null)

      let response
      if (method === 'GET') {
        response = await axios.get(url)
      } else if (method === 'POST') {
        response = await axios.post(url, data)
      } else if (method === 'PUT') {
        response = await axios.put(url, data)
      } else if (method === 'DELETE') {
        response = await axios.delete(url)
      }

      return response.data
    } catch (err) {
      const errorMessage = err.response?.data?.error || err.message || 'Unknown error'
      setError(errorMessage)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  const clearError = useCallback(() => setError(null), [])

  return { loading, error, call, clearError }
}

export default useApi
