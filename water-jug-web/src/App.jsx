import { useState, useEffect } from 'react'
import styled from 'styled-components'
import WaterJugPuzzle from './components/WaterJugPuzzle'

const AppContainer = styled.div`
  width: 100%;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background-image: url('/Background.png');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
`;

function App() {
  return (
    <AppContainer>
      <WaterJugPuzzle />
    </AppContainer>
  )
}

export default App