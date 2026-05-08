import request from './request'

export const loginApi = (payload) => request.post('/login', payload)

export const meApi = () => request.get('/me')
