import request from './request'

export const listClassesApi = () => request.get('/class')

export const createClassApi = (payload) => request.post('/class', payload)

export const updateClassApi = (id, payload) => request.put(`/class/${id}`, payload)

export const deleteClassApi = (id) => request.delete(`/class/${id}`)
