import { useState, useEffect } from 'react'
import styled from 'styled-components'

const PuzzleContainer = styled.div`
  width: 800px;
  height: 600px;
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
`;

const Header = styled.div`
  width: 100%;
  display: flex;
  justify-content: center;
  margin-bottom: 20px;
`;

const Logo = styled.img`
  height: 60px;
`;

const Title = styled.h1`
  color: #d4af37;
  font-size: 32px;
  text-align: center;
  margin-top: 10px;
`;

const GameContainer = styled.div`
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  background-color: rgba(44, 24, 16, 0.8);
  border: 2px solid #d4af37;
  border-radius: 10px;
  padding: 20px;
`;

const Timer = styled.div`
  position: absolute;
  top: 20px;
  right: 20px;
  color: #d4af37;
  font-size: 18px;
  font-weight: bold;
  background-color: rgba(44, 24, 16, 0.8);
  padding: 5px 10px;
  border-radius: 5px;
  border: 1px solid #d4af37;
`;

const CodeContainer = styled.div`
  width: 90%;
  height: 300px;
  background-color: #2c1810;
  border: 2px solid #d4af37;
  border-radius: 5px;
  margin: 20px 0;
  padding: 15px;
  overflow-y: auto;
  color: white;
  font-family: monospace;
  white-space: pre-wrap;
`;

const SkipButton = styled.button`
  background-color: #8b4513;
  color: white;
  border: none;
  border-radius: 5px;
  padding: 8px 20px;
  font-size: 16px;
  cursor: pointer;
  margin-top: 10px;
  &:hover {
    background-color: #a0522d;
  }
`;

const WaterJugPuzzle = () => {
  const [time, setTime] = useState(3600); // 1 hour in seconds
  const [code] = useState(`#initialize the jug and thier capacity 
a = int(input("Enter Jug A Capacity: "))
b = int(input("Enter Jug B Capacity: "))
ai = int(input("Initially Water in Jug A: "))
bi = int(input("Initially Water in Jug B: "))
af = int(input("Final State of Jug A: "))
bf = int(input("Final State of Jug B: "))
#print List Of Operations
print("List Of Operations You can Do:\n")
print("1.Fill Jug A Completely\n")
print("2.Fill Jug B Completely\n")
print("3.Empty Jug A Completely\n")
print("4.Empty Jug B Completely\n")
print("5.Pour From Jug A till Jug B filled Completely or A becomes empty\n")
print("6.Pour From Jug B till Jug A filled Completely or B becomes empty\n")
print("7.Pour all From Jug B to Jug A\n")
print("8.Pour all From Jug A to Jug B\n")
#loop 
while ((ai != af or bi != bf)):
    op = int(input("Enter the Operation: "))
    if (op == 1):
        ai = a
    elif (op == 2):
        bi = b
    elif (op == 3):
        ai = 0
    elif (op == 4):
        bi = 0
    elif (op == 5):
        if (b-bi > ai):
            bi = ai+bi
            ai = 0
        else:
            ai = ai-(b-bi)
            bi = b
    elif (op == 6):
            if (a-ai > bi):
                ai = ai+bi
                bi = 0
            else:
                bi = bi-(a-ai)
                ai = a
    elif (op == 7):
        ai = ai+bi
        bi = 0
    elif (op == 8):
        bi = bi+ai
        ai = 0
    print(ai, bi)`)

  useEffect(() => {
    const timer = setInterval(() => {
      setTime(prevTime => {
        if (prevTime <= 1) {
          clearInterval(timer);
          return 0;
        }
        return prevTime - 1;
      });
    }, 1000);

    return () => clearInterval(timer);
  }, []);

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  };

  return (
    <PuzzleContainer>
      <Header>
        <Logo src="/Main CQ heading.png" alt="Campus Quest Logo" />
      </Header>
      
      <Title>WATER JUG</Title>
      
      <Timer>TIME : {formatTime(time)}</Timer>
      
      <GameContainer>
        <CodeContainer>
          {code}
        </CodeContainer>
        
        <SkipButton>SKIP</SkipButton>
      </GameContainer>
    </PuzzleContainer>
  )
}

export default WaterJugPuzzle