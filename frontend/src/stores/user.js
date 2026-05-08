import { defineStore } from 'pinia'

const STORAGE_KEY = 'sm_user_state'

const loadFromStorage = () => {
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    return raw ? JSON.parse(raw) : { token: '', username: '', role: '' }
  } catch (e) {
    return { token: '', username: '', role: '' }
  }
}

export const useUserStore = defineStore('user', {
  state: () => loadFromStorage(),
  getters: {
    isLoggedIn: (state) => !!state.token,
    isAdmin: (state) => state.role === 'admin'
  },
  actions: {
    setUser({ token, username, role }) {
      this.token = token
      this.username = username
      this.role = role
      localStorage.setItem(
        STORAGE_KEY,
        JSON.stringify({ token, username, role })
      )
    },
    logout() {
      this.token = ''
      this.username = ''
      this.role = ''
      localStorage.removeItem(STORAGE_KEY)
    }
  }
})
