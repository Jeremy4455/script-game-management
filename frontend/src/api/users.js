import api from './request'

export function getDMs(params) {
  return api.get('/dm/', { params })
}

export function createPlayer(data) {
  return api.post('/players/', data)
}
