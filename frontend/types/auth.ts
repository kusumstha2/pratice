

export interface User {
  id: number;
  fullname: string;
  email: string;
  phone: string;   
  role: string;
}



export interface AuthTokens {
  access: string;
  refresh: string;
}



export interface RegisterPayload {
  fullname: string;
  phone: string;
  email: string;
  password: string;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export interface LogoutPayload {
  refresh: string;
}



export interface RegisterResponse {
  user: User;
  tokens: AuthTokens;
}

export interface LoginResponse {
  user: User;
  tokens: AuthTokens;
}

export interface RefreshResponse {
  access: string;
  refresh?: string; 
}

export interface LogoutResponse {
  detail: string;
}



export interface ApiFieldErrors {
  [field: string]: string[];  
}

export interface ApiErrorResponse {
  detail?: string;
  errors?: ApiFieldErrors;
  code?: string;
}