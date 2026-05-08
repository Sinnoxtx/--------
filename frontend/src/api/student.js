import request from './request'

export const listStudentsApi = () => request.get('/student')

export const createStudentApi = (payload) => request.post('/student', payload)

export const updateStudentApi = (id, payload) => request.put(`/student/${id}`, payload)

export const deleteStudentApi = (id) => request.delete(`/student/${id}`)
