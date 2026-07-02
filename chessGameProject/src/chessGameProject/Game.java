package chessGameProject;
import java.util.*;
public class Game {
	private Position lastFrom;
	private Position lastTo;
	private Piece lastPiece;
	private Board board;
	private Color turn;
	public Scanner input;
	public Game() {
		board= new Board();
		turn= Color.WHITE;
		input = new Scanner(System.in);
	}
	public void play() {
		while(!checkMate(turn)) {
			Position from=null;
			Position to=null;
			board.PrintBoard();
			System.out.println(turn +" to play:");
			boolean moved = false;
			while(! moved) {
				try {
					System.out.println("Piece to move: ");
					from= new Position(input.next());
					if(board.getBoard()[from.getRow()][from.getColumn()]==null) {
						System.out.println("THERE IS NO PIECE IN CHOOSEN SQUARE!.");
						continue;
					}
					if(board.getBoard()[from.getRow()][from.getColumn()].getColor() != turn) {
						System.out.println("NOT YOUR PIECE!.");
						continue;
					}
					System.out.println("Where to move: ");
					to= new Position(input.next());
					if(makeAMove(turn,from,to))
						moved=true;
					else
						System.out.println("Illegal Move! try again.");
				}catch(OutOfBoardException e) {
					System.out.println(e.getMessage()+"\nTry again");
				}
			}
			if(canPromote(turn)) {
				boolean prmoted=false;
				while(!prmoted) {
					System.out.print("Choose your promotion:"
							+ "\nQ (for Queen)."
							+ "\nR (for Rook)."
							+ "\nN (for Knight)."
							+ "\nB (for Bishiop)\n");
					String promotion = input.next();
					switch(promotion){
						case"Q" ->{
							board.getBoard()[to.getRow()][to.getColumn()]= new Queen(turn);
							prmoted=true;
						}
						case "R" ->{
							board.getBoard()[to.getRow()][to.getColumn()]= new Rook(turn);
							prmoted=true;;
						}
						case "N" ->{
							board.getBoard()[to.getRow()][to.getColumn()]= new Night(turn);
							prmoted=true;;
						}
						case "B" ->{
							board.getBoard()[to.getRow()][to.getColumn()]= new Bishop(turn);
							prmoted=true;;
						}
						default ->{
							System.out.println("try again.");
						}
					}
				}
			}
			Color opponent=(turn==Color.WHITE)?Color.BLACK:Color.WHITE;
			if(inStaleMate(opponent)){
				board.PrintBoard();
				System.out.print(opponent+" is in STALEMATE! DRAW!");
				break;
			}
			else if(checkMate(opponent)) {
				board.PrintBoard();
				System.out.print("Checkmate! "+ turn+" has won.");
				break;
			}else if(inCheck(opponent)) {
				System.out.println(opponent +" is in check!");
			}
			lastFrom= from;
			lastTo=to;
			lastPiece=board.getBoard()[to.getRow()][to.getColumn()];
			switchTurn();
		}
		
	}
	public boolean makeAMove(Color c, Position from, Position to) {
		Piece[][] b=board.getBoard();
		Piece p= b[from.getRow()][from.getColumn()];
		if(p==null||from.isSameSquare(to)|| p.color != turn)//a piece is there ,no Move attempt, and piece belongs to the player who has the turn
			return false;
		if(canCastle(turn,from,to)) {
			castle(turn,to);
			return true;
		}
		if(kingNotSafeAfterMove(c,from,to))
			return false;
		if(canEnPassant(from,to)) {
			enpassant(from,to);
			return true;
		}
		if(p.legalMove(b, from, to)) {
			board.move(from, to);
			return true;
		}
		return false;
	}
	public void switchTurn() {
		turn=(turn==Color.WHITE)? Color.BLACK:Color.WHITE;
	}
	public boolean givesCheck(Color c,Position from, Position to) {
		Piece p= board.getPieceat(from);
	    Position pOfKing=board.getKingPosition(c);
		return(p.legalMove(board.getBoard(), to, pOfKing));
	}
	public boolean inCheck(Color c) {
		Position pOfKing= board.getKingPosition(c);
		for(int i=0;i<8;i++) {
			for(int j=0;j<8;j++) {
				if(board.getBoard()[i][j]!=null && board.getBoard()[i][j].color!= c) {
					Position p=new Position(i,j);
					if(board.getPieceat(p).legalMove(board.getBoard(),p , pOfKing))
						return true;
				}
			}
		}
		return false;
	}
	public boolean kingNotSafeAfterMove(Color c,Position from, Position to)  {
		Piece initial = board.getBoard()[from.getRow()][from.getColumn()];
		Piece terminal = board.getBoard()[to.getRow()][to.getColumn()];
		try {
			board.getBoard()[to.getRow()][to.getColumn()]=initial;
			board.getBoard()[from.getRow()][from.getColumn()]=null;
			if(inCheck(c)) {
				return true;
			}
			return false;
		}finally {
			board.getBoard()[from.getRow()][from.getColumn()]=initial;
			board.getBoard()[to.getRow()][to.getColumn()]= terminal;
		}
	}
	public boolean canCastle(Color c,Position from, Position to) {
		int row=(c==Color.WHITE)? 7:0;// row for black or white?
		boolean kingSide=(to.getColumn()==6);
		int rookCol= (kingSide)?7:0;
		Position path=(kingSide)? to:new Position(row,to.getColumn()-1);
		Piece king=board.getBoard()[row][4];
		if(!(king instanceof King) || !(king.first))
				return false;
		if(!(board.getBoard()[from.getRow()][from.getColumn()] instanceof King 
				&& Math.abs(from.getColumn()-to.getColumn())==2
				&& from.getRow()==row && row==to.getRow()
				&&board.getBoard()[row][4].isNotBlockedInAStraightLine(board.getBoard(),from,path)
				&&board.getBoard()[row][rookCol] instanceof Rook
				&&board.getBoard()[row][rookCol].first))
			return false;
		if(inCheck(c))
			return false;
		if(kingSide) 
			return kingSafeAt(c,new Position(row,5))&&kingSafeAt(c,new Position(row,6));
		else
			return kingSafeAt(c,new Position(row,3))&&kingSafeAt(c,new Position(row,2));
	}
	public void castle(Color c, Position to) {
		int row=(c==Color.WHITE)? 7:0;// row for black or white?;
		boolean kingSide=(to.getColumn()==6);
		board.getBoard()[row][4].moved();
		if(kingSide) {
			board.getBoard()[row][6]=board.getBoard()[row][4];
			board.getBoard()[row][4]=null;
			board.getBoard()[row][5]=board.getBoard()[row][7];
			board.getBoard()[row][7]=null;
			board.getBoard()[row][5].moved();
		}
		else {
			board.getBoard()[row][2]=board.getBoard()[row][4];
			board.getBoard()[row][4]=null;
			board.getBoard()[row][3]=board.getBoard()[row][0];
			board.getBoard()[row][0]=null;
			board.getBoard()[row][3].moved();
		}	
	}
	public boolean kingSafeAt(Color c,Position square ){
		Position pOfKing = board.getKingPosition(c);
		Piece king = board.getBoard()[pOfKing.getRow()][pOfKing.getColumn()];
		Piece original= board.getBoard()[square.getRow()][square.getColumn()];
		board.getBoard()[square.getRow()][square.getColumn()]=king;
		board.getBoard()[pOfKing.getRow()][pOfKing.getColumn()]=null;
		boolean isSafe = !inCheck(c);
		board.getBoard()[pOfKing.getRow()][pOfKing.getColumn()]=king;
		board.getBoard()[square.getRow()][square.getColumn()]= original;
		return isSafe;
	}
	public boolean checkMate(Color c) {
	    if (!inCheck(c))
	        return false;
	    for (int row = 0; row < 8; row++) {
	        for (int col = 0; col < 8; col++) {
	            Piece p = board.getBoard()[row][col];
	            if (p != null && p.color == c) {// for every square in the board if the square has a Piece of the same color
	                Position from = new Position(row, col);
	                for (int ro = 0; ro < 8; ro++) {
	                    for (int co = 0; co < 8; co++) {// try every move if one turns out safe for the king then return false
	                        Position to = new Position(ro, co);
	                        if ((p.legalMove(board.getBoard(), from, to) ||canEnPassant(from,to))//move is legal 
	                                && !kingNotSafeAfterMove(c,from, to)) {// king is safe after move
	                            return false;
	                        }
	                    }
	                }
	            }
	        }
	    }
	    return true;
	}
	public boolean canPromote(Color c) {
		int row = (c==Color.WHITE)? 0:7;
		for(int i=0;i<8;i++) {
			if(board.getBoard()[row][i] instanceof Pawan) {
				return true;
			}
		}
		return false;	
	}
	public boolean canEnPassant(Position from, Position to) {
		Piece p = board.getPieceat(from);
		if(! (lastPiece instanceof Pawan) 
				|| Math.abs(lastTo.getRow()-lastFrom.getRow())!=2
				||!(p instanceof Pawan))
			return false;
		int forward= (p.color==Color.WHITE)? -1:1;
		boolean diagonal = to.getRow()== from.getRow()+forward 
				&& Math.abs(to.getColumn()-from.getColumn())==1;
		boolean besieds = lastTo.getRow()== from.getRow()
				&& lastTo.getColumn()== to.getColumn();
		return diagonal && besieds;
	}
	public void enpassant(Position from, Position to) {
		board.move(from, to);
		board.getBoard()[lastTo.getRow()][lastTo.getColumn()] = null;
	}
	public boolean inStaleMate(Color c) {
		if(inCheck(c))
			return false;
		for(int row=0;row<8;row++) {
			for(int col=0; col<8; col++) {
				Piece p = board.getBoard()[row][col];
	            if (p != null && p.color == c) {
	            	Position from= new Position(row,col);
	            	for(int ro=0;ro<8;ro++) {
	            		for(int co=0; co<8;co++) {
	            			Position to = new Position(ro,co);
	            			if(((p.legalMove(board.getBoard(), from, to) ||canEnPassant(from,to))//move is legal 
	                                && !kingNotSafeAfterMove(c,from, to)))// can move
	            				return false;
	            		}
	            	}
	            }
			}
		}
		return true;
	}
}

